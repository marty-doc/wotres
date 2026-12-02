# tutorial.gui.Scaleform.hints.proxy

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/tutorial.gui.Scaleform.hints.proxy
- **Objects:** 66
- **Updated:** 2026-12-02 11:23:09

## Objects

### tutorial.gui.Scaleform.hints.proxy

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/gui/Scaleform/hints/proxy.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTION_TAGS", 
    "APP_NAME_SPACE", 
    "ClickEvent", 
    "EVENT_BUS_SCOPE", 
    "EnabledChangeEvent", 
    "Event", 
    "GUI_EFFECT_NAME", 
    "HintsProxy", 
    "SfLobbyProxy", 
    "TUTORIAL_TRIGGER_TYPES", 
    "VisibleChangeEvent", 
    "absolute_import", 
    "effects_player", 
    "events", 
    "g_eventBus", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.APP_NAME_SPACE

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

### tutorial.gui.Scaleform.hints.proxy.ClickEvent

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

### tutorial.gui.Scaleform.hints.proxy.EVENT_BUS_SCOPE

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

### tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent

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

### tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent.getStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent.getStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.hints.proxy.GUI_EFFECT_NAME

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

### tutorial.gui.Scaleform.hints.proxy.HintsProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_HintsProxy__load", 
    "_HintsProxy__onAppInitialized", 
    "_HintsProxy__onImportantHintShowing", 
    "_HintsProxy__onItemFound", 
    "_HintsProxy__onItemLost", 
    "_HintsProxy__onTriggerActivated", 
    "_HintsProxy__onUpdateTutorialHints", 
    "fini", 
    "hideHint", 
    "init", 
    "showHint"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onAppInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onImportantHintShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onItemFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onItemLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onUpdateTutorialHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy.hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.HintsProxy.showHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.HintsProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy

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

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__findView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onAnimationComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Animation, Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onAppInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onComponentLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, msg, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.clearScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getItemsOnScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getSceneID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getViewsAliases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.goToScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.invokeCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isEffectRunning

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isGuiDialogDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isTutorialDialogDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dialogID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isTutorialWindowDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isViewPresent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.loadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.reloadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowID, windowType, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showServiceMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, msgTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.stopEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.gui.Scaleform.hints.proxy.TUTORIAL_TRIGGER_TYPES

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

### tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent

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

### tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent.getStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent.getStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- tutorial.gui.Scaleform.hints.proxy.GUI_EFFECT_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy - **IMPORTS** -> tutorial.gui.Scaleform.effects_player (Runtime module namespace reference)
- tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent.getStateName (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.EnabledChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.APP_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy - **IMPORTS** -> Event (Runtime module namespace reference)
- tutorial.gui.Scaleform.hints.proxy - **IMPORTS** -> weakref (Runtime module namespace reference)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **INHERITS** -> tutorial.gui.GUIProxy (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onComponentFound (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.lock (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_PROPERTY** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.app (Runtime property descriptor)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__unload (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isTutorialWindowDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showServiceMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.stopEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onAnimationComplete (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getViewsAliases (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isViewPresent (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isGuiDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.init (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isEffectRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.isTutorialDialogDisplayed (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.loadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.invokeCommand (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getSceneID (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showI18nMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.reloadConfig (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showAwardWindow (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.closeView (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getViewSettings (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.playEffect (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onComponentLost (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__load (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__findView (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.goToScene (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.clearScene (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoaded (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadError (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.getItemsOnScene (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewDisposed (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onAppInitialized (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.release (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy._SfLobbyProxy__onViewLoadInit (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.showMessage (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.SfLobbyProxy.hideWaiting (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent.getStateName (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.VisibleChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.TUTORIAL_TRIGGER_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.ClickEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **INHERITS** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy (Runtime class __bases__)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onAppInitialized (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onItemFound (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy.hideHint (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy.showHint (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy.init (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onItemLost (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__load (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onUpdateTutorialHints (Runtime class dictionary)
- tutorial.gui.Scaleform.hints.proxy.HintsProxy - **DECLARES_METHOD** -> tutorial.gui.Scaleform.hints.proxy.HintsProxy._HintsProxy__onImportantHintShowing (Runtime class dictionary)