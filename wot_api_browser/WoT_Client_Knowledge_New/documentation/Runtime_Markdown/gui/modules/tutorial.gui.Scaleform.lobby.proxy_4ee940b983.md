# tutorial.gui.Scaleform.lobby.proxy

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/tutorial.gui.Scaleform.lobby.proxy
- **Objects:** 165
- **Updated:** 2026-12-02 11:23:09

## Objects

### tutorial.gui.Scaleform.lobby.proxy

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/Scaleform/lobby/proxy.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "CLIENT_CHECKED_TRIGGERS", 
    "ClickEvent", 
    "ClickOutsideEvent", 
    "DisableEvent", 
    "EVENT_BUS_SCOPE", 
    "EnableEvent", 
    "EnabledChangeEvent", 
    "EscEvent", 
    "GUICommandsFactory", 
    "GUIEffectScope", 
    "GUIProxy", 
    "GUI_EFFECT_NAME", 
    "HANGAR_LOADING_STATE", 
    "IGuiLoader", 
    "IStatisticsCollector", 
    "ITutorialLoader", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PROTO_TYPE", 
    "SCH_CLIENT_MSG_TYPE", 
    "SFViewLoadParams", 
    "SfLobbyProxy", 
    "SoftException", 
    "SystemMessages", 
    "TUTORIAL_TRIGGER_TYPES", 
    "VisibleChangeEvent", 
    "Waiting", 
    "WindowLayer", 
    "_AppEvent", 
    "_EventClassByTriggerType", 
    "_TEvent", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "gui_config", 
    "proto_getter", 
    "sf_lobby", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.APP_NAME_SPACE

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

### tutorial.gui.Scaleform.lobby.proxy.ClickEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.ClickOutsideEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.DisableEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.EVENT_BUS_SCOPE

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

### tutorial.gui.Scaleform.lobby.proxy.EnableEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getStateName", 
    "getStateValue"
  ], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent.getStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent.getStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.EscEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_factory", 
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory._factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIEffectScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPONENT", 
    "SCENE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "clear", 
    "closePopUps", 
    "closeView", 
    "findItem", 
    "fini", 
    "getDispatcher", 
    "getGuiRoot", 
    "getItemsOnScene", 
    "getSceneID", 
    "goToScene", 
    "hideWaiting", 
    "init", 
    "invokeCommand", 
    "isEffectRunning", 
    "isGuiDialogDisplayed", 
    "isTutorialDialogDisplayed", 
    "isTutorialWindowDisplayed", 
    "isViewPresent", 
    "loadConfig", 
    "lock", 
    "playEffect", 
    "release", 
    "reloadConfig", 
    "setDispatcher", 
    "show", 
    "showI18nMessage", 
    "showMessage", 
    "showServiceMessage", 
    "showWaiting", 
    "stopEffect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.closePopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.findItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getDispatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getGuiRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getItemsOnScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getSceneID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.goToScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.invokeCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isEffectRunning

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isGuiDialogDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isTutorialDialogDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dialogID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isTutorialWindowDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isViewPresent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.loadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.reloadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.setDispatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dispatcher)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showServiceMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, msgTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUIProxy.stopEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.GUIProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.GUI_EFFECT_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "PLAY_ANIMATION", 
    "SET_CRITERIA", 
    "SET_ITEM_PROPS", 
    "SET_TRIGGER", 
    "SET_VIEW_CRITERIA", 
    "SHOW_DIALOG", 
    "SHOW_HINT", 
    "SHOW_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.HANGAR_LOADING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader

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

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IGuiLoader"
}

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Platform and System Integration

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.hintsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.isTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.tutorialID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### tutorial.gui.Scaleform.lobby.proxy.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### tutorial.gui.Scaleform.lobby.proxy.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### tutorial.gui.Scaleform.lobby.proxy.PROTO_TYPE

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

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams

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

### tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_SfLobbyProxy__findView", 
    "_SfLobbyProxy__guiLoader", 
    "_SfLobbyProxy__load", 
    "_SfLobbyProxy__onAnimationComplete", 
    "_SfLobbyProxy__onAppInitialized", 
    "_SfLobbyProxy__onComponentFound", 
    "_SfLobbyProxy__onComponentLost", 
    "_SfLobbyProxy__onTriggerActivated", 
    "_SfLobbyProxy__onViewDisposed", 
    "_SfLobbyProxy__onViewLoadError", 
    "_SfLobbyProxy__onViewLoadInit", 
    "_SfLobbyProxy__onViewLoaded", 
    "_SfLobbyProxy__tutorialLoader", 
    "_SfLobbyProxy__unload", 
    "app", 
    "clear", 
    "clearScene", 
    "closeView", 
    "fini", 
    "getItemsOnScene", 
    "getSceneID", 
    "getViewSettings", 
    "getViewsAliases", 
    "goToScene", 
    "hideWaiting", 
    "init", 
    "invokeCommand", 
    "isEffectRunning", 
    "isGuiDialogDisplayed", 
    "isTutorialDialogDisplayed", 
    "isTutorialWindowDisplayed", 
    "isViewPresent", 
    "loadConfig", 
    "lock", 
    "playEffect", 
    "proto", 
    "release", 
    "reloadConfig", 
    "showAwardWindow", 
    "showI18nMessage", 
    "showMessage", 
    "showServiceMessage", 
    "showWaiting", 
    "statsCollector", 
    "stopEffect"
  ], 
  "bases": [
    "tutorial.gui.GUIProxy"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__findView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onAnimationComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Animation, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onAppInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onComponentLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, msg, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.clearScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getItemsOnScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getSceneID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getViewsAliases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.goToScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.invokeCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isEffectRunning

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isGuiDialogDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isTutorialDialogDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dialogID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isTutorialWindowDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isViewPresent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.loadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.reloadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowID, windowType, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showServiceMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, msgTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.stopEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### tutorial.gui.Scaleform.lobby.proxy.TUTORIAL_TRIGGER_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getStateName", 
    "getStateValue"
  ], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent.getStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent.getStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.Waiting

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

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

### tutorial.gui.Scaleform.lobby.proxy.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.Waiting"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.WindowLayer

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

### tutorial.gui.Scaleform.lobby.proxy._AppEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATING", 
    "DESTROYED", 
    "INITIALIZED", 
    "INITIALIZING", 
    "ns"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy._AppEvent.ns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy._AppEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy._TEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IMPORTANT_HINT_SHOWING", 
    "ON_ANIMATION_COMPLETE", 
    "ON_COMPONENT_FOUND", 
    "ON_COMPONENT_LOST", 
    "ON_TRIGGER_ACTIVATED", 
    "START_TRAINING", 
    "STOP_TRAINING", 
    "UPDATE_TUTORIAL_HINTS", 
    "getState"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy._TEvent.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy._TEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.lobby.proxy.proto_getter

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

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.lobby.proxy.proto_getter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.lobby.proxy.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- tutorial.gui.Scaleform.lobby.proxy.GUI_EFFECT_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.reset (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.getStatistics (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.update (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.getSessionData (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.start (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.APP_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent.getStateName (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.VisibleChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ClickOutsideEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.EscEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy._AppEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy._AppEvent - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy._AppEvent.ns (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.run (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.cancelCallback (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.isOpened (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.rollback (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.show (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.isResumeLocked (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.snapshort (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.close (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.hide (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.getSuspendedWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.resume (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.isSuspended (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.isVisible (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.suspend (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.getWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting.getWaitingView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.Waiting - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.Waiting._Waiting__getWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy._TEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy._TEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy._TEvent.getState (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby.proxy.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby.proxy.ClickEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy - **IMPORTS** -> tutorial.doc_loader.gui_config (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby.proxy.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.show (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.lock (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getDispatcher (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showServiceMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.stopEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.closePopUps (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isGuiDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isTutorialDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isEffectRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.loadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.invokeCommand (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getSceneID (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.setDispatcher (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showI18nMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.reloadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.closeView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.playEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isViewPresent (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.goToScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getGuiRoot (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.isTutorialWindowDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.getItemsOnScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.release (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.showMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.findItem (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUIProxy.hideWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.DisableEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent.getStateName (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.EnabledChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUIEffectScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy - **IMPORTS** -> weakref (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby.proxy - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **INHERITS** -> tutorial.gui.GUIProxy (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onComponentFound (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.lock (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.app (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__unload (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isTutorialWindowDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showServiceMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.stopEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onAnimationComplete (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getViewsAliases (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isViewPresent (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isGuiDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isEffectRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.isTutorialDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.loadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.invokeCommand (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getSceneID (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showI18nMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.reloadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showAwardWindow (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.closeView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getViewSettings (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.playEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onComponentLost (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__load (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__findView (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.goToScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.clearScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoaded (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadError (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.getItemsOnScene (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewDisposed (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onAppInitialized (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.release (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadInit (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.showMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy.hideWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.EnableEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.SFViewLoadParams.uiImpl (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.TUTORIAL_TRIGGER_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory.invoke (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.GUICommandsFactory._factory (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.entitiesFactory (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.scale (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.resourceManager (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.uiLogger (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.formatters (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.init (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.layoutManager (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.windowsManager (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.systemLocale (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.IGuiLoader - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.lobby.proxy.IGuiLoader.tutorial (Runtime property descriptor)
- tutorial.gui.Scaleform.lobby.proxy.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- tutorial.gui.Scaleform.lobby.proxy.proto_getter - **DECLARES_METHOD** -> tutorial.gui.Scaleform.lobby.proxy.proto_getter.get (Runtime class dictionary)
- tutorial.gui.Scaleform.lobby.proxy.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)