# gui.impl.lobby.mode_selector.battle_session_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.battle_session_view
- **Objects:** 109
- **Updated:** 2026-12-02 11:12:38

## Objects

### gui.impl.lobby.mode_selector.battle_session_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/battle_session_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BattleSessionModel", 
    "BattleSessionView", 
    "EVENT_BUS_SCOPE", 
    "EmblemSize", 
    "IExternalLinksController", 
    "ILobbyContext", 
    "LoadViewEvent", 
    "R", 
    "SFViewLoadParams", 
    "TOURNAMENT_CONFIG", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_GLOBAL_MAP_URL", 
    "_TOURNAMENTS_URL", 
    "adisp_process", 
    "dependency", 
    "fillMenuSharedItems", 
    "g_clanCache", 
    "g_eventBus", 
    "getClanEmblemURL", 
    "isTournamentEnabled", 
    "navigateTo", 
    "showTournaments", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getClanIcon", 
    "getClanName", 
    "getIsInClan", 
    "getIsTournamentLinkIGB", 
    "getMenuItems", 
    "getMenuItemsType", 
    "getModeId", 
    "getModeName", 
    "onClanClicked", 
    "onCloseClicked", 
    "onGlobalMapClicked", 
    "onNavigate", 
    "onTournamentsClicked", 
    "setClanIcon", 
    "setClanName", 
    "setIsInClan", 
    "setIsTournamentLinkIGB", 
    "setMenuItems", 
    "setModeId", 
    "setModeName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getClanIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getClanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getIsInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getIsTournamentLinkIGB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getMenuItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setClanIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setClanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setIsInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setIsTournamentLinkIGB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattleSessionView__clanClickedHandler", 
    "_BattleSessionView__externalLinks", 
    "_BattleSessionView__globalMapClickedHandler", 
    "_BattleSessionView__lobbyContext", 
    "_BattleSessionView__onServerSettingsChanged", 
    "_BattleSessionView__openUrl", 
    "_BattleSessionView__tournamentsClickedHandler", 
    "_BattleSessionView__updateMenuItems", 
    "_BattleSessionView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__clanClickedHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__globalMapClickedHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__openUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__tournamentsClickedHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__updateMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.battle_session_view.EmblemSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "SIZE_128", 
    "SIZE_16", 
    "SIZE_256", 
    "SIZE_32", 
    "SIZE_64", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.EmblemSize._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.EmblemSize"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController.externalAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, params, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController.open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.battle_session_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.SFViewLoadParams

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.SFViewLoadParams"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.TOURNAMENT_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tournament_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.VIEW_ALIAS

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.battle_session_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.battle_session_view._GLOBAL_MAP_URL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

globalMapURL

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view._TOURNAMENTS_URL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tournamentsURL

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.mode_selector.battle_session_view.fillMenuSharedItems

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.getClanEmblemURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanDbID, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.isTournamentEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.navigateTo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.battle_session_view.showTournaments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

## Relationships

- gui.impl.lobby.mode_selector.battle_session_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setModeId (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getModeName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getIsInClan (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getIsTournamentLinkIGB (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setIsTournamentLinkIGB (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getClanName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setModeName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setClanIcon (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setClanName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getMenuItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setMenuItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.setIsInClan (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getClanIcon (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionModel.getModeId (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.mode_selector.battle_session_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.mode_selector.battle_session_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.mode_selector.battle_session_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.mode_selector.battle_session_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.battle_session_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.mode_selector.battle_session_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.battle_session_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.EmblemSize - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.EmblemSize - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.EmblemSize._member_type_ (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__openUrl (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._getEvents (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__clanClickedHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__updateModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__tournamentsClickedHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__updateMenuItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.BattleSessionView._BattleSessionView__globalMapClickedHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.battle_session_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.impl.lobby.mode_selector.battle_session_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.battle_session_view.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController.getURL (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.battle_session_view.IExternalLinksController.open (Runtime class dictionary)
- gui.impl.lobby.mode_selector.battle_session_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)