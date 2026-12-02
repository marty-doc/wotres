# last_stand.gui.impl.lobby.base_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.base_view
- **Objects:** 140
- **Updated:** 2026-12-02 11:20:49

## Objects

### last_stand.gui.impl.lobby.base_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BaseView", 
    "CachedBlur", 
    "EventDialogWindow", 
    "EventLobbyNotificationWindow", 
    "EventLobbyWindow", 
    "FullScreenDialogWindowWrapper", 
    "IAppLoader", 
    "IGlobalListener", 
    "ILSController", 
    "LobbyNotificationWindow", 
    "LobbyWindow", 
    "R", 
    "SwitcherPresenter", 
    "ViewComponent", 
    "ViewImpl", 
    "WindowLayer", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.BaseView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.BaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.BaseView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.BaseView._onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.BaseView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.BaseView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.BaseView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.BaseView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.CachedBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.CachedBlur._CachedBlur__updateRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.CachedBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.CachedBlur.changeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.CachedBlur.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.base_view.CachedBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.CachedBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.CachedBlur.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.CachedBlur.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.CachedBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.EventDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EventDialogWindow__appLoader", 
    "_EventDialogWindow__getContainerManager", 
    "_EventDialogWindow__onViewLoaded", 
    "_EventDialogWindow__resetBlur", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper"
  ]
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__getContainerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__resetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EventLobbyNotificationWindow__appLoader", 
    "_EventLobbyNotificationWindow__onViewLoaded", 
    "_finalize", 
    "_initialize", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._EventLobbyNotificationWindow__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventLobbyWindow__appLoader", 
    "_EventLobbyWindow__onViewLoaded", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### last_stand.gui.impl.lobby.base_view.EventLobbyWindow._EventLobbyWindow__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.createIfNotExist

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.base_view.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.base_view.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.base_view.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.base_view.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.base_view.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### last_stand.gui.impl.lobby.base_view.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.base_view.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.base_view.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.LobbyWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### last_stand.gui.impl.lobby.base_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.LobbyWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.LobbyWindow.getInstances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewComponent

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

### last_stand.gui.impl.lobby.base_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.base_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.base_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.base_view.WindowLayer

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

## Relationships

- last_stand.gui.impl.lobby.base_view.BaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.BaseView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.BaseView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.BaseView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.BaseView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.BaseView._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.BaseView.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.BaseView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.BaseView._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow.load (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._EventLobbyNotificationWindow__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.CachedBlur.addRect (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.CachedBlur.enable (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.CachedBlur.removeRect (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.base_view.CachedBlur.enabled (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.CachedBlur.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.CachedBlur.disable (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.CachedBlur.changeRect (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.base_view.CachedBlur.config (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__getContainerManager (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventDialogWindow._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventDialogWindow._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__resetBlur (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.base_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.LobbyWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.LobbyWindow._getParent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.LobbyWindow.getInstances (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.base_view.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.base_view.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow.load (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.EventLobbyWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventLobbyWindow._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventLobbyWindow._EventLobbyWindow__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyWindow - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.EventLobbyWindow._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.base_view.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.SwitcherPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.SwitcherPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.changeSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.createBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.attachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.getAppStateID (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.createLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.detachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.showLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.getSpaceID (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.syncCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.destroyLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.getApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.handleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.base_view.IAppLoader.destroyBattle (Runtime class dictionary)