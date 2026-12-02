# gui.app_loader.loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.app_loader.loader
- **Objects:** 123
- **Updated:** 2026-12-02 11:03:50

## Objects

### gui.app_loader.loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/app_loader/loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AppLoader", 
    "ApplicationStateID", 
    "Event", 
    "GameplayStatesObserver", 
    "IAppFactory", 
    "IAppLoader", 
    "IGlobalSpace", 
    "IWaitingWorker", 
    "_CTRL_FLAG", 
    "_EmptyFactory", 
    "_EmptyWaitingWorker", 
    "_logger", 
    "events", 
    "g_eventBus", 
    "logging", 
    "spaces", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.ARENA_GUI_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_AppLoader__getCreatedApps", 
    "_AppLoader__onAppDestroyed", 
    "_AppLoader__onAppInitialized", 
    "_AppLoader__onAppInitializing", 
    "_AppLoader__updateSpace", 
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
    "setupSpace", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IAppLoader"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader._AppLoader__getCreatedApps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader._AppLoader__onAppDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader._AppLoader__onAppInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader._AppLoader__onAppInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader._AppLoader__updateSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSpace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.setupSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.app_loader.loader.AppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.app_loader.loader.ApplicationStateID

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.GameplayStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_GameplayStatesObserver__clearTracker", 
    "_GameplayStatesObserver__proxy", 
    "_GameplayStatesObserver__tracker", 
    "fini", 
    "gameplay", 
    "getStateIDs", 
    "init", 
    "isObservingState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.loader.GameplayStatesObserver._GameplayStatesObserver__clearTracker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.loader.GameplayStatesObserver.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.loader.GameplayStatesObserver.getStateIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.loader.GameplayStatesObserver.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.loader.GameplayStatesObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.loader.GameplayStatesObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.loader.IAppFactory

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.createBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.goToBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.goToBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.goToLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.goToLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.hasApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.hideBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.hideLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.loadBattlePage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.reloadLobbyPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.app_loader.loader.IAppFactory.showBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppFactory.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.app_loader.loader.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.app_loader.loader.IGlobalSpace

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IGlobalSpace.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IGlobalSpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.loader.IGlobalSpace.hideGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IGlobalSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IGlobalSpace.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IGlobalSpace.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS, appState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IGlobalSpace.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IGlobalSpace.updateGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.loader.IWaitingWorker.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.getSuspendedWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.getWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBlocking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.app_loader.loader.IWaitingWorker.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.isWaitingShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader.IWaitingWorker.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._CTRL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getWaitingWorker"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IAppFactory"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyFactory.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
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
    "suspend"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IWaitingWorker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.getSuspendedWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.getWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBlocking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.app_loader.loader._EmptyWaitingWorker.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.isWaitingShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._EmptyWaitingWorker.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.loader._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.app_loader.loader._EmptyFactory - **INHERITS** -> skeletons.gui.app_loader.IAppFactory (Runtime class __bases__)
- gui.app_loader.loader._EmptyFactory - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyFactory.getWaitingWorker (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.loadBattlePage (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.getWaitingWorker (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.handleKey (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.goToBattlePage (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.attachCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.createLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.hideLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.showBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.hideBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.hasApp (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.goToLogin (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.detachCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.showLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.goToBattleLoading (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.getDefLobbyApp (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.syncCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.destroyLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.getDefBattleApp (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.reloadLobbyPackages (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.getApp (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.createBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.destroy (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.goToLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory - **DECLARES_METHOD** -> gui.app_loader.loader.IAppFactory.destroyBattle (Runtime class dictionary)
- gui.app_loader.loader - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.app_loader.loader._EmptyWaitingWorker - **INHERITS** -> skeletons.gui.app_loader.IWaitingWorker (Runtime class __bases__)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.cancelCallback (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.suspend (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.rollback (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.show (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.getWaitingTask (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.isResumeLocked (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.resume (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.isSuspended (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.close (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.hide (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.isWaitingShown (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader._EmptyWaitingWorker.getWaitingView (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **INHERITS** -> skeletons.gui.app_loader.IAppLoader (Runtime class __bases__)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.changeSpace (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.getWaitingWorker (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.handleKey (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.switchAccountEntity (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.attachCursor (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.getAppStateID (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.fini (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader._AppLoader__onAppInitialized (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader._AppLoader__onAppInitializing (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.setupSpace (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.getDefBattleApp (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.createLobby (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.detachCursor (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader._AppLoader__updateSpace (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader._AppLoader__onAppDestroyed (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.showLobby (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.init (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.getSpaceID (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader._AppLoader__getCreatedApps (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.destroyLobby (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.getApp (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.createBattle (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.syncCursor (Runtime class dictionary)
- gui.app_loader.loader.AppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.AppLoader.destroyBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.changeSpace (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.createBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.attachCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.fini (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.createLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.detachCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.showLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.syncCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.init (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.getApp (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.handleKey (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader - **DECLARES_METHOD** -> gui.app_loader.loader.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.cancelCallback (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.suspend (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.rollback (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.show (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.isResumeLocked (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.snapshort (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.close (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.hide (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.getWaitingTask (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.resume (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.isSuspended (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.isWaitingShown (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker - **DECLARES_METHOD** -> gui.app_loader.loader.IWaitingWorker.getWaitingView (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.loader.IGlobalSpace.setup (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.loader.IGlobalSpace.init (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.loader.IGlobalSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.loader.IGlobalSpace.update (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.loader.IGlobalSpace.fini (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.loader.IGlobalSpace.showGUI (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.loader.IGlobalSpace.updateGUI (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.loader.IGlobalSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.loader - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.app_loader.loader.ApplicationStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader - **IMPORTS** -> gui.app_loader.spaces (Runtime module namespace reference)
- gui.app_loader.loader.GameplayStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.app_loader.loader.GameplayStatesObserver - **DECLARES_METHOD** -> gui.app_loader.loader.GameplayStatesObserver.onStateChanged (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver - **DECLARES_METHOD** -> gui.app_loader.loader.GameplayStatesObserver.getStateIDs (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver - **DECLARES_METHOD** -> gui.app_loader.loader.GameplayStatesObserver.init (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver - **DECLARES_METHOD** -> gui.app_loader.loader.GameplayStatesObserver.fini (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver - **DECLARES_METHOD** -> gui.app_loader.loader.GameplayStatesObserver.isObservingState (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver - **DECLARES_METHOD** -> gui.app_loader.loader.GameplayStatesObserver._GameplayStatesObserver__clearTracker (Runtime class dictionary)
- gui.app_loader.loader - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.app_loader.loader._CTRL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.app_loader.loader - **IMPORTS** -> Event (Runtime module namespace reference)