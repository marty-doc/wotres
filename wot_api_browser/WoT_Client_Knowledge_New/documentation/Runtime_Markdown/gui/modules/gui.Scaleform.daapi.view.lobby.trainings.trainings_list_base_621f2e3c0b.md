# gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base
- **Objects:** 101
- **Updated:** 2026-12-02 11:02:20

## Objects

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/trainings/trainings_list_base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ArenaType", 
    "EVENT_BUS_SCOPE", 
    "ICONS_SIZES", 
    "ILegacyListener", 
    "ILobbyContext", 
    "LeavePrbAction", 
    "LobbySubView", 
    "LobbySubViewEnv", 
    "OBSERVERS_BONUS_TYPES", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_MAX_OBSERVERS_IN_TEAM", 
    "R", 
    "SFViewLoadParams", 
    "TRAININGS_SOUND_SPACE", 
    "TrainingFormMeta", 
    "TrainingsListBase", 
    "VIEW_ALIAS", 
    "Waiting", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getArenaFullName", 
    "getArenaImage", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ICONS_SIZES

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

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LeavePrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubViewEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.PREBATTLE_MAX_OBSERVERS_IN_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TRAININGS_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setInfoS", 
    "as_setListS", 
    "createTrainingRequest", 
    "joinTrainingRequest", 
    "onEscape", 
    "onLeave"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.as_setInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.as_setListS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.createTrainingRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.joinTrainingRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, prbClusterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.onLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TrainingsListBase__doLeave", 
    "_TrainingsListBase__setViewData", 
    "_createTrainingRoom", 
    "_dispose", 
    "_getViewData", 
    "_lobbyContext", 
    "_populate", 
    "onEscape", 
    "onLeave", 
    "onLegacyListReceived", 
    "onWindowMinimize", 
    "sendData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._TrainingsListBase__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._TrainingsListBase__setViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._createTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onLegacyListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.sendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listData, playersTotal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.getArenaFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.getArenaImage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.sendData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onLegacyListReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._TrainingsListBase__doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._getViewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._createTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._TrainingsListBase__setViewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.createTrainingRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.joinTrainingRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.onLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.as_setListS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ICONS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubViewEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)