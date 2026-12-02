# gui.impl.lobby.page.fight_start

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.fight_start
- **Objects:** 141
- **Updated:** 2026-12-02 11:12:47

## Objects

### gui.impl.lobby.page.fight_start

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/fight_start.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "FightStartModel", 
    "FightStartPresenter", 
    "IHangarGuiController", 
    "ILobbyContext", 
    "IPlatoonController", 
    "IPrbListener", 
    "LobbyStateFlags", 
    "PREBATTLE_TYPE", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "events", 
    "findExtensionTooltip", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "getEpicBattlesOnlyVehicleTooltipData", 
    "getLobbyStateMachine", 
    "getPreviewTooltipData", 
    "isNotPBSPreview", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.fight_start.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.fight_start.FightStartModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getTooltip", 
    "setTooltip"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.fight_start.FightStartModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.fight_start.FightStartModel.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.fight_start.FightStartModel.setTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.fight_start.FightStartPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_FightStartPresenter__createTooltipText", 
    "_FightStartPresenter__hangarGuiCtrl", 
    "_FightStartPresenter__lobbyContext", 
    "_FightStartPresenter__onUpdatePrbControls", 
    "_FightStartPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onFightButtonUpdate", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.fight_start.FightStartPresenter._FightStartPresenter__createTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.FightStartPresenter._FightStartPresenter__onUpdatePrbControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.fight_start.FightStartPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.fight_start.FightStartPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.fight_start.FightStartPresenter._onFightButtonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.fight_start.FightStartPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.fight_start.FightStartPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.page.fight_start.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.page.fight_start.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.page.fight_start.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.page.fight_start.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.page.fight_start.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.page.fight_start.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.page.fight_start.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.page.fight_start.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.page.fight_start.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.page.fight_start.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.fight_start.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.fight_start.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### gui.impl.lobby.page.fight_start.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.fight_start.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.fight_start.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.fight_start.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.fight_start.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.fight_start.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.page.fight_start.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.fight_start.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.fight_start.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.fight_start.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.fight_start.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.fight_start.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.fight_start.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.fight_start.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.fight_start.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.fight_start.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.fight_start.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.fight_start.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.findExtensionTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pValidation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.fight_start.g_currentPreviewVehicle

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.fight_start.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.page.fight_start.getEpicBattlesOnlyVehicleTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.fight_start.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.fight_start.getPreviewTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.fight_start.isNotPBSPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.page.fight_start - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.page.fight_start.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.FightStartPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.FightStartPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.FightStartPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.FightStartPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.FightStartPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.FightStartPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.FightStartPresenter._onFightButtonUpdate (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.FightStartPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.FightStartPresenter._FightStartPresenter__createTooltipText (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.FightStartPresenter._FightStartPresenter__onUpdatePrbControls (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.FightStartModel - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.FightStartModel.setTooltip (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartModel - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.FightStartModel.getTooltip (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartModel - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.FightStartModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.fight_start - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.page.fight_start.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.page.fight_start.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.page.fight_start - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.fight_start.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.page.fight_start - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.page.fight_start.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.fight_start.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.page.fight_start - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)