# gui.Scaleform.app_factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.app_factory
- **Objects:** 190
- **Updated:** 2026-12-02 11:00:40

## Objects

### gui.Scaleform.app_factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/app_factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AS3_AppFactory", 
    "AlwaysValidObject", 
    "BATTLE_SHARED_LAYOUTS_CONFIG", 
    "BattleEntry", 
    "BattleReplay", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "EmptyAppFactory", 
    "GUI_SETTINGS", 
    "IAppFactory", 
    "IGuiLoader", 
    "LobbyEntry", 
    "PackageImporter", 
    "RANDOM_BATTLE_PAGE_CONFIG", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "VIEW_BATTLE_PAGE_CONFIG_BY_ARENA_GUI_TYPE", 
    "WaitingWorker", 
    "WindowFlags", 
    "_CTRL_FLAG", 
    "_SPACE", 
    "_logger", 
    "absolute_import", 
    "app_settings", 
    "collectScaleformBattlePackages", 
    "collectScaleformLobbyPackages", 
    "createAppFactory", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_overrideScaleFormViewsConfig", 
    "g_windowsStoredData", 
    "logging", 
    "sf_config", 
    "typing", 
    "viewitems", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.ARENA_GUI_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_AS3_AppFactory__apps", 
    "_AS3_AppFactory__closeApp", 
    "_AS3_AppFactory__ctrlModeFlags", 
    "_AS3_AppFactory__gui", 
    "_AS3_AppFactory__importer", 
    "_AS3_AppFactory__packages", 
    "_AS3_AppFactory__waiting", 
    "_loadBattlePage", 
    "_setActive", 
    "_toggleBattleLoading", 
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
    "getMainWindow", 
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
    "skeletons.gui.app_loader.IAppFactory"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory._AS3_AppFactory__closeApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory._loadBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory._setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory._toggleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toggle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.createBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.getMainWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

### gui.Scaleform.app_factory.AS3_AppFactory.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.goToBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.goToBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.goToLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.goToLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.hasApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.hideBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.hideLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.loadBattlePage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.reloadLobbyPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.AS3_AppFactory.showBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AS3_AppFactory.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.Scaleform.app_factory.AlwaysValidObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_makeName", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AlwaysValidObject._makeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, parentName, nodeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AlwaysValidObject"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.AlwaysValidObject.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.AlwaysValidObject"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_BattleEntry__getCursorFromContainer", 
    "_createColorSchemeManager", 
    "_createContainerManager", 
    "_createContextMenuManager", 
    "_createCursorManager", 
    "_createGlobalVarsManager", 
    "_createGraphicsOptimizationManager", 
    "_createImageManager", 
    "_createLoaderManager", 
    "_createPopoverManager", 
    "_createSoundManager", 
    "_createToolTipManager", 
    "_createTutorialManager", 
    "_createTweenManager", 
    "_createUILoggerManager", 
    "_createUtilsManager", 
    "_createVoiceChatManager", 
    "_getRequiredLibraries", 
    "_loadWaiting", 
    "_setup", 
    "afterCreate", 
    "beforeDelete", 
    "enterGuiControlMode", 
    "handleKey", 
    "hasGuiControlModeConsumers", 
    "leaveGuiControlMode", 
    "registerGuiKeyHandler", 
    "unregisterGuiKeyHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.application.AppEntry"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._BattleEntry__getCursorFromContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createColorSchemeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createContainerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createContextMenuManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.app_factory.BattleEntry._createCursorManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createGlobalVarsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.app_factory.BattleEntry._createImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createLoaderManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createPopoverManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createToolTipManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createTutorialManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createTweenManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createUILoggerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.app_factory.BattleEntry._createUtilsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._createVoiceChatManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.app_factory.BattleEntry._getRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._loadWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry._setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry.enterGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry.hasGuiControlModeConsumers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *consumersIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry.leaveGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.app_factory.BattleEntry.registerGuiKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.Scaleform.app_factory.BattleEntry.unregisterGuiKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.Scaleform.app_factory.EVENT_BUS_SCOPE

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

### gui.Scaleform.app_factory.EmptyAppFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "getWaitingWorker", 
    "reloadLobbyPackages"
  ], 
  "bases": [
    "shared_utils.AlwaysValidObject", 
    "skeletons.gui.app_loader.IAppFactory"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.EmptyAppFactory.createBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.EmptyAppFactory.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.EmptyAppFactory.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.app_factory.EmptyAppFactory.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.app_factory.EmptyAppFactory.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.EmptyAppFactory.reloadLobbyPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.app_factory.IAppFactory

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.createBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.goToBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.goToBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.goToLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.goToLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.hasApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.hideBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.hideLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.loadBattlePage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.reloadLobbyPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.IAppFactory.showBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.IAppFactory.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.Scaleform.app_factory.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.Scaleform.app_factory.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.Scaleform.app_factory.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.app_factory.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.LobbyEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_LobbyEntry__finiLSM", 
    "_LobbyEntry__getWaitingFromContainer", 
    "_LobbyEntry__initLSM", 
    "_createCacheManager", 
    "_createColorSchemeManager", 
    "_createContainerManager", 
    "_createContextMenuManager", 
    "_createCursorManager", 
    "_createEventLogMgr", 
    "_createGameInputManager", 
    "_createGlobalVarsManager", 
    "_createGraphicsOptimizationManager", 
    "_createImageManager", 
    "_createLoaderManager", 
    "_createPopoverManager", 
    "_createSoundManager", 
    "_createToolTipManager", 
    "_createTutorialManager", 
    "_createTweenManager", 
    "_createUILoggerManager", 
    "_createUtilsManager", 
    "_createVoiceChatManager", 
    "_getRequiredLibraries", 
    "_loadWaiting", 
    "_setup", 
    "afterCreate", 
    "beforeDelete", 
    "loadView", 
    "stateMachine", 
    "waitingManager"
  ], 
  "bases": [
    "gui.Scaleform.framework.application.AppEntry"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__finiLSM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__getWaitingFromContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__initLSM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createCacheManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createColorSchemeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createContainerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createContextMenuManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.app_factory.LobbyEntry._createCursorManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createEventLogMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.app_factory.LobbyEntry._createGameInputManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.app_factory.LobbyEntry._createGlobalVarsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.app_factory.LobbyEntry._createImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createLoaderManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createPopoverManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createToolTipManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createTutorialManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createTweenManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createUILoggerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.app_factory.LobbyEntry._createUtilsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._createVoiceChatManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.app_factory.LobbyEntry._getRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._loadWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry._setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

### gui.Scaleform.app_factory.LobbyEntry.stateMachine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.LobbyEntry.waitingManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.PackageImporter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PackageImporter__guiLoader", 
    "_aliases", 
    "_contextMenuTypes", 
    "_getHandlesWithoutExtensionOverride", 
    "_handlers", 
    "_loadPackage", 
    "_stateMachineConfigurators", 
    "getAliasesByPackage", 
    "getLoadedPackages", 
    "isPackageLoaded", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.PackageImporter._getHandlesWithoutExtensionOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlers, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Localization and Text, Resources and Configuration

### gui.Scaleform.app_factory.PackageImporter._loadPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, arenaGuiType, isExtention)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.PackageImporter.getAliasesByPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.PackageImporter.getLoadedPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.PackageImporter.isPackageLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.PackageImporter.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.PackageImporter.unload

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.SFViewLoadParams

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

### gui.Scaleform.app_factory.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.SFViewLoadParams"
}

### gui.Scaleform.app_factory.VIEW_ALIAS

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

### gui.Scaleform.app_factory.WaitingWorker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_WaitingWorker__appFactory", 
    "_WaitingWorker__blocking", 
    "_WaitingWorker__closeTransitionInLobby", 
    "_WaitingWorker__isShown", 
    "_WaitingWorker__nonBlocking", 
    "_WaitingWorker__onAppDestroyed", 
    "_WaitingWorker__onAppInitialized", 
    "_WaitingWorker__onBlockingWaitingDisposed", 
    "_WaitingWorker__onNonBlockingWaitingDisposed", 
    "_WaitingWorker__onViewLoaded", 
    "_WaitingWorker__resumeLockers", 
    "_WaitingWorker__suspendStack", 
    "_WaitingWorker__swtichTransitionToTriggerMode", 
    "_WaitingWorker__transition", 
    "_WaitingWorker__transitionMessageID", 
    "_WaitingWorker__waitingStack", 
    "_hasAlwaysOnTopWaiting", 
    "_hasBlockingWaiting", 
    "_hideWaiting", 
    "_insertToStack", 
    "_showWaiting", 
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
    "start", 
    "stop", 
    "suspend"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IWaitingWorker"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__closeTransitionInLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nonBlocking, blocking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onAppDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onAppInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onBlockingWaitingDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onNonBlockingWaitingDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__swtichTransitionToTriggerMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._hasAlwaysOnTopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._hasBlockingWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._insertToStack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker._showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.app_factory.WaitingWorker.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.getSuspendedWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.getWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBlocking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

### gui.Scaleform.app_factory.WaitingWorker.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.isWaitingShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WaitingWorker.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.app_factory._CTRL_FLAG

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory._SPACE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.app_factory.collectScaleformBattlePackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.collectScaleformLobbyPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.app_factory.createAppFactory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (forceEmptyFactory=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.app_factory.g_windowsStoredData

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_WindowsStoredDataManager__targetMask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_WindowsStoredDataManager__isStarted", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_WindowsStoredDataManager__storedData", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__supported", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_WindowsStoredDataManager__trustedCriteria", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__loader", 
      "type": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
    }
  ], 
  "class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.app_factory.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.app_factory.PackageImporter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.app_factory.PackageImporter.load (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.app_factory.PackageImporter._getHandlesWithoutExtensionOverride (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.app_factory.PackageImporter.unload (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.app_factory.PackageImporter.isPackageLoaded (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.app_factory.PackageImporter._loadPackage (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.app_factory.PackageImporter.getAliasesByPackage (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.app_factory.PackageImporter.getLoadedPackages (Runtime class dictionary)
- gui.Scaleform.app_factory - **IMPORTS** -> gui.Scaleform.daapi.settings.config (Runtime module namespace reference)
- gui.Scaleform.app_factory - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.app_factory.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.BattleEntry - **INHERITS** -> gui.Scaleform.framework.application.AppEntry (Runtime class __bases__)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry.leaveGuiControlMode (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry.handleKey (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry.unregisterGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._BattleEntry__getCursorFromContainer (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._setup (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry.hasGuiControlModeConsumers (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry.enterGuiControlMode (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry.registerGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.BattleEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **INHERITS** -> skeletons.gui.app_loader.IAppFactory (Runtime class __bases__)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.goToBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.attachCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.hideLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.createLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.syncCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory._toggleBattleLoading (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.destroyLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.createBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.destroy (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.destroyBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.loadBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory._loadBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory._setActive (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.showBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.hideBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.hasApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.goToLogin (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.detachCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.showLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.goToBattleLoading (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory._AS3_AppFactory__closeApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.reloadLobbyPackages (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.getApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.handleKey (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.goToLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AS3_AppFactory.getMainWindow (Runtime class dictionary)
- gui.Scaleform.app_factory - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.app_factory - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.app_factory.WaitingWorker - **INHERITS** -> skeletons.gui.app_loader.IWaitingWorker (Runtime class __bases__)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.cancelCallback (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.suspend (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.rollback (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._hasAlwaysOnTopWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.show (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._hideWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.stop (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.snapshort (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._showWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__closeTransitionInLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.close (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__swtichTransitionToTriggerMode (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.isWaitingShown (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.hide (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.getWaitingTask (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.getWaitingView (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.resume (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.isSuspended (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._insertToStack (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onAppDestroyed (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.start (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onBlockingWaitingDisposed (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onNonBlockingWaitingDisposed (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._hasBlockingWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onAppInitialized (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory - **INHERITS** -> shared_utils.AlwaysValidObject (Runtime class __bases__)
- gui.Scaleform.app_factory.EmptyAppFactory - **INHERITS** -> skeletons.gui.app_loader.IAppFactory (Runtime class __bases__)
- gui.Scaleform.app_factory.EmptyAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.EmptyAppFactory.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.EmptyAppFactory.reloadLobbyPackages (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.EmptyAppFactory.destroyLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.EmptyAppFactory.createBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.EmptyAppFactory.createLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.EmptyAppFactory.destroyBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.app_factory.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.app_factory.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.app_factory._CTRL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.IAppFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.loadBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.handleKey (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.goToBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.attachCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.createLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.hideLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.showBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.hideBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.hasApp (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.goToLogin (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.detachCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.showLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.goToBattleLoading (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.syncCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.destroyLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.reloadLobbyPackages (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.getApp (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.createBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.destroy (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.goToLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.app_factory.IAppFactory.destroyBattle (Runtime class dictionary)
- gui.Scaleform.app_factory - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.app_factory - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.app_factory - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.app_factory._SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.LobbyEntry - **INHERITS** -> gui.Scaleform.framework.application.AppEntry (Runtime class __bases__)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.LobbyEntry.stateMachine (Runtime property descriptor)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.LobbyEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__getWaitingFromContainer (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__initLSM (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry.loadView (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._setup (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__finiLSM (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.app_factory.LobbyEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.app_factory - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.app_factory - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager (Instance found in module global namespace)
- gui.Scaleform.app_factory - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.app_factory - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.app_factory - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.app_factory.AlwaysValidObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.AlwaysValidObject - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AlwaysValidObject._makeName (Runtime class dictionary)
- gui.Scaleform.app_factory.AlwaysValidObject - **DECLARES_METHOD** -> gui.Scaleform.app_factory.AlwaysValidObject.getName (Runtime class dictionary)
- gui.Scaleform.app_factory.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.app_factory.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.app_factory.SFViewLoadParams.uiImpl (Runtime property descriptor)