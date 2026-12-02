# gui.Scaleform.daapi.view.lobby.profile.ProfileWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.profile.ProfileWindow
- **Objects:** 131
- **Updated:** 2026-12-02 11:01:45

## Objects

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ClanListener", 
    "CreateInviteCtx", 
    "EVENT_BUS_SCOPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "MessengerStorageDescriptor", 
    "PROFILE", 
    "PROTO_TYPE", 
    "ProfileWindow", 
    "ProfileWindowMeta", 
    "R", 
    "UsersStorage", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_settings", 
    "getProfileCommonInfo", 
    "makeString", 
    "proto_getter", 
    "showClanInviteSystemMsg"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "settingsCore", 
    "startClanListening", 
    "stopClanListening", 
    "webCtrl"
  ], 
  "bases": [
    "gui.clans.interfaces.IClanListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener.startClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener.stopClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getAccountDbIDs", 
    "getClanDbID", 
    "getComment", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getAccountDbIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.MessengerStorageDescriptor"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 697, 
  "attribute_names": [
    "PROFILE_DROPDOWN_BATTLESTYPE", 
    "PROFILE_DROPDOWN_EXISTENCE", 
    "PROFILE_DROPDOWN_LABELS_ALL", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESOLO", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESQUAD", 
    "PROFILE_DROPDOWN_LABELS_CLAN", 
    "PROFILE_DROPDOWN_LABELS_COMP7", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_DRAGON", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_GRIFFIN", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_MANTICORE", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_PEGASUS", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_1", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_2", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_3", 
    "PROFILE_DROPDOWN_LABELS_ENUM", 
    "PROFILE_DROPDOWN_LABELS_EPICRANDOM", 
    "PROFILE_DROPDOWN_LABELS_FALLOUT", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_BATTLES", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_SORTIES", 
    "PROFILE_DROPDOWN_LABELS_HISTORICAL", 
    "PROFILE_DROPDOWN_LABELS_RANDOM", 
    "PROFILE_DROPDOWN_LABELS_RANKED", 
    "PROFILE_DROPDOWN_LABELS_RANKED_10X10", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM_SEASON", 
    "PROFILE_DROPDOWN_LABELS_TEAM", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLESWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLESWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_ATTACKS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_ATTACKS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_DEFENCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_DEFENCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_AVGRESOURCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_AVGRESOURCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_TOTALRESOURCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_TOTALRESOURCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIEWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIEWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_LOOTING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_LOOTING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_RESOURCE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_RESOURCE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_HITS", 
    "PROFILE_PARAMS_TOOLTIP_HITS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_HITS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_KDR", 
    "PROFILE_PARAMS_TOOLTIP_KDR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_KDR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERYDISABLED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERYDISABLED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXPDISABLED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXPDISABLED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGPOINTS_BODY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE.get_ranked_season_lbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE.profile_dropdown_labels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_ProfileWindow__checkUserRosterInfo", 
    "_ProfileWindow__dossierResyncHandler", 
    "_ProfileWindow__getSectionDataObject", 
    "_ProfileWindow__isEnabledInRoaming", 
    "_ProfileWindow__updateAddToClanBtn", 
    "_ProfileWindow__updateUserInfo", 
    "_dispose", 
    "_onUserActionReceived", 
    "_populate", 
    "itemsCache", 
    "lobbyContext", 
    "onClanEnableChanged", 
    "onWindowClose", 
    "onWindowCloseByIndex", 
    "proto", 
    "registerFlashComponent", 
    "userAddFriend", 
    "userAddToClan", 
    "userCreatePrivateChannel", 
    "userSetIgnored", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta", 
    "gui.clans.clan_helpers.ClanListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__checkUserRosterInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__dossierResyncHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__getSectionDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, tooltip, alias, linkage, uiId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__isEnabledInRoaming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__updateAddToClanBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__updateUserInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.onClanEnableChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.onWindowCloseByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.userAddFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.userAddToClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.userCreatePrivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.userSetIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "as_addFriendAvailableS", 
    "as_addToClanAvailableS", 
    "as_addToClanVisibleS", 
    "as_setCreateChannelAvailableS", 
    "as_setIgnoredAvailableS", 
    "as_setInitDataS", 
    "userAddFriend", 
    "userAddToClan", 
    "userCreatePrivateChannel", 
    "userSetIgnored"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_addFriendAvailableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_addToClanAvailableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_addToClanVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_setCreateChannelAvailableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_setIgnoredAvailableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.userAddFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.userAddToClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.userCreatePrivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.userSetIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.R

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.g_playerEvents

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.getProfileCommonInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userName, dossier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.proto_getter"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.showClanInviteSystemMsg

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.ProfileWindowMeta.ProfileWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **INHERITS** -> gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__dossierResyncHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.userSetIgnored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.onWindowCloseByIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.userCreatePrivateChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__updateUserInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.userAddToClan (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.onClanEnableChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.userAddFriend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__getSectionDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__updateAddToClanBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__isEnabledInRoaming (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindow._ProfileWindow__checkUserRosterInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.userCreatePrivateChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.userAddToClan (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.userSetIgnored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.userAddFriend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_addFriendAvailableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_addToClanAvailableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_setIgnoredAvailableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_addToClanVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ProfileWindowMeta.as_setCreateChannelAvailableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getAccountDbIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.CreateInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener - **INHERITS** -> gui.clans.interfaces.IClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener.startClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ClanListener.stopClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)