# skeletons.gui.app_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.app_loader
- **Objects:** 81
- **Updated:** 2026-12-02 11:22:45

## Objects

### skeletons.gui.app_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/app_loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ApplicationStateID", 
    "Event", 
    "GuiGlobalSpaceID", 
    "IAppFactory", 
    "IAppLoader", 
    "IGlobalSpace", 
    "IWaitingWidget", 
    "IWaitingWorker", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.ApplicationStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "NOT_CREATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.app_loader.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.Event"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.app_loader.GuiGlobalSpaceID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "createBattle", 
    "createLobby", 
    "destroy", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "getApp", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getWaitingWorker", 
    "goToBattleLoading", 
    "goToBattlePage", 
    "goToLobby", 
    "goToLogin", 
    "handleKey", 
    "hasApp", 
    "hideBattle", 
    "hideLobby", 
    "loadBattlePage", 
    "reloadLobbyPackages", 
    "showBattle", 
    "showLobby", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.createBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### skeletons.gui.app_loader.IAppFactory.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.goToBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.goToBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.goToLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.goToLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.hasApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.hideBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.hideLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.loadBattlePage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.reloadLobbyPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, User Interface

### skeletons.gui.app_loader.IAppFactory.showBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppFactory.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppFactory"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### skeletons.gui.app_loader.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### skeletons.gui.app_loader.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IGlobalSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "getSpaceID", 
    "hideGUI", 
    "init", 
    "setup", 
    "showGUI", 
    "update", 
    "updateGUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IGlobalSpace.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IGlobalSpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IGlobalSpace.hideGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IGlobalSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IGlobalSpace.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IGlobalSpace.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS, appState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IGlobalSpace.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IGlobalSpace.updateGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWidget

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

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### skeletons.gui.app_loader.IWaitingWidget.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget"
}

**Additional Topics:** User Interface, Client-Server Communication, Crew and Skills, Equipment and Consumables

### skeletons.gui.app_loader.IWaitingWidget.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### skeletons.gui.app_loader.IWaitingWidget.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### skeletons.gui.app_loader.IWaitingWidget.setCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget"
}

**Additional Topics:** User Interface, Client-Server Communication, Crew and Skills, Equipment and Consumables

### skeletons.gui.app_loader.IWaitingWidget.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### skeletons.gui.app_loader.IWaitingWorker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "cancelCallback", 
    "close", 
    "getSuspendedWaitingTask", 
    "getWaitingTask", 
    "getWaitingView", 
    "hide", 
    "isResumeLocked", 
    "isSuspended", 
    "isWaitingShown", 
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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### skeletons.gui.app_loader.IWaitingWorker.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.getSuspendedWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.getWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBlocking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### skeletons.gui.app_loader.IWaitingWorker.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.isWaitingShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### skeletons.gui.app_loader.IWaitingWorker.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.app_loader.IAppFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.loadBattlePage (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.getWaitingWorker (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.handleKey (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.goToBattlePage (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.attachCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.createLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.hideLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.showBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.hideBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.hasApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.goToLogin (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.detachCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.showLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.goToBattleLoading (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.getDefLobbyApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.syncCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.destroyLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.getDefBattleApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.reloadLobbyPackages (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.getApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.createBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.destroy (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.goToLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppFactory.destroyBattle (Runtime class dictionary)
- skeletons.gui.app_loader.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.ApplicationStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.changeSpace (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.getWaitingWorker (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.createBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.switchAccountEntity (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.attachCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.getAppStateID (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.fini (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.createLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.detachCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.showLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.getSpaceID (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.syncCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.destroyLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.getDefBattleApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.init (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.getApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.handleKey (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader - **DECLARES_METHOD** -> skeletons.gui.app_loader.IAppLoader.destroyBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IGlobalSpace - **DECLARES_METHOD** -> skeletons.gui.app_loader.IGlobalSpace.setup (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace - **DECLARES_METHOD** -> skeletons.gui.app_loader.IGlobalSpace.init (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace - **DECLARES_METHOD** -> skeletons.gui.app_loader.IGlobalSpace.hideGUI (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace - **DECLARES_METHOD** -> skeletons.gui.app_loader.IGlobalSpace.update (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace - **DECLARES_METHOD** -> skeletons.gui.app_loader.IGlobalSpace.fini (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace - **DECLARES_METHOD** -> skeletons.gui.app_loader.IGlobalSpace.showGUI (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace - **DECLARES_METHOD** -> skeletons.gui.app_loader.IGlobalSpace.updateGUI (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace - **DECLARES_METHOD** -> skeletons.gui.app_loader.IGlobalSpace.getSpaceID (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IWaitingWidget - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWidget.cancelCallback (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWidget.setCallback (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWidget.showWaiting (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWidget.setBackgroundImage (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWidget.hideWaiting (Runtime class dictionary)
- skeletons.gui.app_loader - **IMPORTS** -> typing (Runtime module namespace reference)
- skeletons.gui.app_loader.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- skeletons.gui.app_loader.Event - **DECLARES_METHOD** -> skeletons.gui.app_loader.Event.clear (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.cancelCallback (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.suspend (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.rollback (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.show (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.isResumeLocked (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.snapshort (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.close (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.hide (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.getWaitingTask (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.resume (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.isSuspended (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.isWaitingShown (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker - **DECLARES_METHOD** -> skeletons.gui.app_loader.IWaitingWorker.getWaitingView (Runtime class dictionary)