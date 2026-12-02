# gui.Scaleform.daapi.view.lobby.LobbyView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.LobbyView
- **Objects:** 245
- **Updated:** 2026-12-02 11:01:02

## Objects

### gui.Scaleform.daapi.view.lobby.LobbyView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/LobbyView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "IGlobalListener", 
    "IHangarGuiController", 
    "IIGRController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IMapsTrainingController", 
    "IViewLifecycleHandler", 
    "IWaitingWidget", 
    "IWalletController", 
    "InjectComponentAdaptor", 
    "LobbyFooterInject", 
    "LobbyHeaderInject", 
    "LobbyPageMeta", 
    "LobbyPanelInjector", 
    "LobbyView", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PREBATTLE_ALIASES", 
    "PROTO_TYPE", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "SYSTEM_MESSAGES", 
    "SystemMessages", 
    "VEHICLE_PREVIEW_ALIASES", 
    "VIEW_ALIAS", 
    "View", 
    "ViewKey", 
    "ViewKeyDynamic", 
    "ViewLifecycleWatcher", 
    "Waiting", 
    "WindowLayer", 
    "_LobbySubViewsLifecycleHandler", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "battle_selector_items", 
    "collectDynamicViewsForMonitoring", 
    "collectLifecycleHandledSubViews", 
    "collectViewsForMonitoring", 
    "constants", 
    "dependency", 
    "events", 
    "g_prbLoader", 
    "gui", 
    "i18n", 
    "logging", 
    "proto_getter", 
    "registerLifecycleHandledSubViews", 
    "typing", 
    "uniprof"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController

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

### gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController.getRoomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController.getXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "monitoredViewKeys", 
    "onViewAlreadyCreated", 
    "onViewAlreadyLoaded", 
    "onViewCreated", 
    "onViewDestroyed", 
    "onViewLoaded", 
    "onViewLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.monitoredViewKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewAlreadyCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewAlreadyLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cancelCallback", 
    "hideWaiting", 
    "setBackgroundImage", 
    "setCallback", 
    "showWaiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.setCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._createInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._destroyInjected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._injectView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor.getInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyFooterInject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getViewType", 
    "_hangarGuiCtrl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyFooterInject._getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyFooterInject"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyHeaderInject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getViewType", 
    "_hangarGuiCtrl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyHeaderInject._getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyHeaderInject"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "as_closeHelpLayoutS", 
    "as_hideWaitingS", 
    "as_setSubContainerItemsVisibilityS", 
    "as_setWalletStatusS", 
    "as_showHelpLayoutS", 
    "as_showWaitingS", 
    "getSubContainerTypes", 
    "moveSpace", 
    "notifyCursorDragging", 
    "notifyCursorOver3dScene", 
    "setRequiresOldStyle"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_closeHelpLayoutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_hideWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_setSubContainerItemsVisibilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_setWalletStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, walletStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_showHelpLayoutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_showWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.getSubContainerTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.moveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.notifyCursorDragging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDragging)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.notifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.setRequiresOldStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getViewType", 
    "_makeInjectView", 
    "_populate", 
    "destroy", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector._getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_LobbyView__closeHelpLayout", 
    "_LobbyView__handleScreenShotMade", 
    "_LobbyView__hideSubContainerItems", 
    "_LobbyView__onIgrTypeChanged", 
    "_LobbyView__onServerSettingsChange", 
    "_LobbyView__onWalletChanged", 
    "_LobbyView__revealSubContainerItems", 
    "_LobbyView__showHelpLayout", 
    "_LobbyView__updateBattleSelector", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_updateRequiresOldStyle", 
    "bwProto", 
    "create", 
    "hideWaiting", 
    "igrCtrl", 
    "itemsCache", 
    "lobbyContext", 
    "mapsTrainingController", 
    "moveSpace", 
    "notifyCursorDragging", 
    "notifyCursorOver3dScene", 
    "onPrbEntitySwitched", 
    "setRequiresOldStyle", 
    "showWaiting", 
    "wallet"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LobbyPageMeta.LobbyPageMeta", 
    "skeletons.gui.app_loader.IWaitingWidget", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__closeHelpLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__handleScreenShotMade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__hideSubContainerItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__onIgrTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roomType, xpFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__revealSubContainerItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__showHelpLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__updateBattleSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._updateRequiresOldStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.moveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.notifyCursorDragging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDragging)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.notifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.setRequiresOldStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.PERSONAL_MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "AWARDS_1_LINKAGE", 
    "AWARDS_2_LINKAGE", 
    "AWARDS_3_LINKAGE", 
    "AWARDS_4_LINKAGE", 
    "AWARDS_CMP_LINKAGES", 
    "BADGES_1_LINKAGE", 
    "BADGES_2_LINKAGE", 
    "BADGES_3_LINKAGE", 
    "BADGES_4_LINKAGE", 
    "BADGES_5_LINKAGE", 
    "BADGES_CMP_LINKAGES", 
    "CHAIN_BTN_LINKACGE", 
    "FREE_SHEET_PM2_POPOVER", 
    "FREE_SHEET_POPOVER", 
    "OPERATION_COMPLETE_FULL_STATE", 
    "OPERATION_COMPLETE_STATE", 
    "OPERATION_CURRENT_STATE", 
    "OPERATION_DISABLED_STATE", 
    "OPERATION_LOCKED_STATE", 
    "OPERATION_MAIN_AWARD_LINKAGE", 
    "OPERATION_NO_VEHICLE_STATE", 
    "OPERATION_PAUSED_STATE", 
    "OPERATION_POSTPONED_STATE", 
    "OPERATION_STATES", 
    "OPERATION_UNLOCKED_STATE", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_1_ID", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_2_ID", 
    "PERONAL_MISSIONS_PM_TYPE_PERSONAL_MISSION_2", 
    "PERONAL_MISSIONS_PM_TYPE_REGULAR", 
    "PERSONAL_MISSIONS2_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_LINKAGE", 
    "PERSONAL_MISSIONS_MAP_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_OPERATIONS", 
    "PERSONAL_MISSIONS_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_OPERATION_AWARDS_SCREEN_ALIAS", 
    "PERSONAL_MISSIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_PLAN_AT_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_HT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_LT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_MT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_1_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_2_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_QUEST_AWARD_SCREEN_ALIAS", 
    "PERSONAL_MISSION_BROWSER_VIEW_ALIAS", 
    "PERSONAL_MISSION_FIRST_ENTRY_AWARD_VIEW_ALIAS", 
    "PM_S1_PLAN_1_URL", 
    "PM_S1_PLAN_2_URL", 
    "PM_S1_PLAN_3_URL", 
    "PM_S1_PLAN_4_URL", 
    "PM_S1_PLAN_5_URL", 
    "PM_S2_PLAN_1_LINKAGE", 
    "PM_S2_PLAN_1_URL", 
    "PM_S2_PLAN_2_LINKAGE", 
    "PM_S2_PLAN_2_URL", 
    "PM_S2_PLAN_3_LINKAGE", 
    "PM_S2_PLAN_3_URL", 
    "PM_S2_PLAN_4_LINKAGE", 
    "PM_S2_PLAN_4_URL", 
    "POST_BATTLE_STATE_DONE", 
    "POST_BATTLE_STATE_FAILED", 
    "POST_BATTLE_STATE_FULL_DONE", 
    "POST_BATTLE_STATE_IN_PROGRESS", 
    "POST_BATTLE_STATE_NONE", 
    "REGION_COMPLETED", 
    "REGION_DISABLED", 
    "REGION_FULLY_COMPLETED", 
    "REGION_IN_PROGRESS", 
    "REGION_NOT_AVAILABLE", 
    "REGION_NOT_COMPLETED", 
    "REGION_ON_PAUSE", 
    "REGION_STATES", 
    "TANK_GIRLS_POPOVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.PREBATTLE_ALIASES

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

### gui.Scaleform.daapi.view.lobby.LobbyView.PROTO_TYPE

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

### gui.Scaleform.daapi.view.lobby.LobbyView.R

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

### gui.Scaleform.daapi.view.lobby.LobbyView.RANKEDBATTLES_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 210, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.LobbyView.View

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.getUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSpace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.LobbyView.View.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.setCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.setupContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.LobbyView.View.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.View.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.View"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewKeyDynamic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View.ViewKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ViewLifecycleWatcher__onViewCreated", 
    "_ViewLifecycleWatcher__onViewDisposed", 
    "_ViewLifecycleWatcher__onViewLoaded", 
    "_ViewLifecycleWatcher__onViewLoading", 
    "_ViewLifecycleWatcher__subscribeOnViewEvents", 
    "_ViewLifecycleWatcher__unsubscribeFromViewEvents", 
    "monitoredViewKeys", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher.monitoredViewKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, containerManager, handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting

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

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.Waiting"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbySubViewsLifecycleHandler__DYNAMIC_VIEWS", 
    "_LobbySubViewsLifecycleHandler__WAITING_LBL", 
    "_LobbySubViewsLifecycleHandler__invalidateWaitingStatus", 
    "onViewCreated", 
    "onViewDestroyed", 
    "onViewLoading"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler._LobbySubViewsLifecycleHandler__invalidateWaitingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler.onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler.onViewDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler.onViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.LobbyView._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.collectDynamicViewsForMonitoring

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyView.collectLifecycleHandledSubViews

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyView.collectViewsForMonitoring

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyView.proto_getter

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

### gui.Scaleform.daapi.view.lobby.LobbyView.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyView.proto_getter"
}

### gui.Scaleform.daapi.view.lobby.LobbyView.registerLifecycleHandledSubViews

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subViews)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.LobbyView.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector._getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.setBackgroundImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWaitingWidget.hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **INHERITS** -> gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.notifyCursorOver3dScene (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_showWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_setSubContainerItemsVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.notifyCursorDragging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_setWalletStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.getSubContainerTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_hideWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.setRequiresOldStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.moveSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_showHelpLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPageMeta.as_closeHelpLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.PERSONAL_MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyHeaderInject - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyHeaderInject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyHeaderInject._getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **INHERITS** -> gui.Scaleform.daapi.view.meta.LobbyPageMeta.LobbyPageMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **INHERITS** -> skeletons.gui.app_loader.IWaitingWidget (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__closeHelpLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__handleScreenShotMade (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__revealSubContainerItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.notifyCursorOver3dScene (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__onWalletChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.notifyCursorDragging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__hideSubContainerItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__onIgrTypeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.create (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__showHelpLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.setRequiresOldStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.moveSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._LobbyView__updateBattleSelector (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyView._updateRequiresOldStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyFooterInject - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyPanelInjector (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.LobbyFooterInject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.LobbyFooterInject._getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewKeyDynamic - **INHERITS** -> gui.Scaleform.framework.entities.View.ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.LobbyView.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler - **INHERITS** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler._LobbySubViewsLifecycleHandler__invalidateWaitingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler.onViewCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler.onViewDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView._LobbySubViewsLifecycleHandler.onViewLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.status (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.isAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IWalletController.isSyncing (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **INHERITS** -> gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.layer (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.viewScope (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.soundManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.View.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> gui (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController.getXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IIGRController.getRoomType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyView.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewAlreadyCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.IViewLifecycleHandler.onViewAlreadyLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.LobbyView.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)