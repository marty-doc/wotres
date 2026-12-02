# gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList
- **Objects:** 107
- **Updated:** 2026-12-02 11:01:41

## Objects

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/BattleSessionList.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AutoInvitesRequester", 
    "BattleSessionList", 
    "BattleSessionListMeta", 
    "ChannelCarouselEvent", 
    "DATA_TYPE", 
    "EVENT_BUS_SCOPE", 
    "FocusEvent", 
    "ILobbyContext", 
    "IWebController", 
    "JoinBattleSessionCtx", 
    "LAZY_CHANNEL", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_TYPE", 
    "PrebattlesListWindow", 
    "R", 
    "SFViewLoadParams", 
    "TARGET_ID", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "channel_num_gen", 
    "dependency", 
    "events", 
    "formatters", 
    "g_eventBus", 
    "getArenaShortName", 
    "stored_window", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AutoInvitesRequester__fetchList", 
    "_AutoInvitesRequester__pe_onPrbAutoInvitesChanged", 
    "getItem", 
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester._AutoInvitesRequester__fetchList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester._AutoInvitesRequester__pe_onPrbAutoInvitesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleSessionList__getClanBattleStartTime", 
    "_BattleSessionList__hideWindow", 
    "_BattleSessionList__onBSListReceived", 
    "_BattleSessionList__requestToJoin", 
    "_BattleSessionList__updateWindowOpenState", 
    "_BattleSessionList__webCtrl", 
    "_dispose", 
    "_populate", 
    "getClientID", 
    "lobbyContext", 
    "onFocusIn", 
    "requestToJoinTeam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow", 
    "gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__getClanBattleStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleSession)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__hideWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__onBSListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__requestToJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__updateWindowOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (window, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (window, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.requestToJoinTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbID, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_refreshListS", 
    "getClientID", 
    "requestToJoinTeam"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.as_refreshListS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.requestToJoinTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbID, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ChannelCarouselEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.DATA_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CAROUSEL_WINDOW", 
    "CHANNEL_WINDOW", 
    "RANGE", 
    "UNIQUE_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.FocusEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "COMPONENT_FOCUSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.JoinBattleSessionCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.LAZY_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "chat", 
    "onWindowClose", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.chat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.R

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.TARGET_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.getArenaShortName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.stored_window

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.chat (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.DATA_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ChannelCarouselEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.TARGET_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.JoinBattleSessionCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.stored_window - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **INHERITS** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.requestToJoinTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__requestToJoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__getClanBattleStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__onBSListReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__hideWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__updateWindowOpenState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.FocusEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.LAZY_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester - **INHERITS** -> gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester._AutoInvitesRequester__pe_onPrbAutoInvitesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.getItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester._AutoInvitesRequester__fetchList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.requestToJoinTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.as_refreshListS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList - **IMPORTS** -> gui.prb_control.formatters (Runtime module namespace reference)