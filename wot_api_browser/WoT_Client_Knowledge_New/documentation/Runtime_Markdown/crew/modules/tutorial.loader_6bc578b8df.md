# tutorial.loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/tutorial.loader
- **Objects:** 165
- **Updated:** 2026-12-02 11:23:10

## Objects

### tutorial.loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AppLoaderListener", 
    "BigWorld", 
    "GlobalStorage", 
    "GuiController", 
    "HintsManager", 
    "ITutorialLoader", 
    "RunCtx", 
    "ScaleformGuiImpl", 
    "SoftException", 
    "TutorialLoader", 
    "WulfGuiImpl", 
    "_BATTLE_DISPATCHER", 
    "_BATTLE_GUI_CONFIG", 
    "_LOBBY_DISPATCHER", 
    "_LOBBY_GUI_CONFIG", 
    "_SETTINGS", 
    "_cache", 
    "_getGuiImplementations", 
    "_logger", 
    "_settings", 
    "absolute_import", 
    "account_helpers", 
    "core", 
    "g_currentVehicle", 
    "loadDescriptorData", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.AppLoaderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_AppLoaderListener__onGUISpaceBeforeEnter", 
    "_AppLoaderListener__onGUISpaceEntered", 
    "_AppLoaderListener__onGUISpaceLeft", 
    "appLoader", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceBeforeEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.AppLoaderListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.AppLoaderListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.AppLoaderListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.loader.AppLoaderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.AppLoaderListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.loader.AppLoaderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.AppLoaderListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### tutorial.loader.GlobalStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_GlobalStorage__default", 
    "_GlobalStorage__storage", 
    "all", 
    "attribute", 
    "clearFlags", 
    "getValue", 
    "onSetValue", 
    "setFlags", 
    "setValue", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.GlobalStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GlobalStorage"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.GlobalStorage.clearFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GlobalStorage"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.GlobalStorage.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attribute)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GlobalStorage"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.GlobalStorage.onSetValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GlobalStorage"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.GlobalStorage.setFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GlobalStorage"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.GlobalStorage.setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GlobalStorage"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.GlobalStorage.value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GlobalStorage"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.GuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_GuiController__addImplsListeners", 
    "_GuiController__descriptions", 
    "_GuiController__doHideEffect", 
    "_GuiController__doSetComponentProps", 
    "_GuiController__doShowEffect", 
    "_GuiController__getClientTrigger", 
    "_GuiController__getComponentViewID", 
    "_GuiController__guiImpls", 
    "_GuiController__hintsWithClientTriggers", 
    "_GuiController__onComponentDisposed", 
    "_GuiController__onComponentFound", 
    "_GuiController__onComponentFoundHandlers", 
    "_GuiController__onEffectCompleted", 
    "_GuiController__onGuiInited", 
    "_GuiController__onTriggerActivated", 
    "_GuiController__removeImplsListeners", 
    "_GuiController__setDescriptions", 
    "_GuiController__setEnabled", 
    "_GuiController__setTriggers", 
    "_GuiController__tryToSetupGui", 
    "_componentProps", 
    "_componentViewBindings", 
    "_components", 
    "_config", 
    "_getGui", 
    "_isEnabled", 
    "_pendingComponentAnimations", 
    "_validate", 
    "clear", 
    "clearTriggers", 
    "closeInteractiveHint", 
    "fini", 
    "getFoundComponentsIDs", 
    "getViewTutorialID", 
    "init", 
    "playComponentAnimation", 
    "setComponentProps", 
    "setCriteria", 
    "setHintsWithClientTriggers", 
    "setTriggers", 
    "setViewCriteria", 
    "setup", 
    "setupViewContextHints", 
    "showInteractiveHint", 
    "stopComponentAnimation"
  ], 
  "bases": [
    "skeletons.tutorial.IGuiController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__addImplsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### tutorial.loader.GuiController._GuiController__doHideEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__doSetComponentProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.GuiController._GuiController__doShowEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, effectType, effectData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__getClientTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__getComponentViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.GuiController._GuiController__onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, componentID, viewTutorialID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.GuiController._GuiController__onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__onGuiInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggerType, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__removeImplsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### tutorial.loader.GuiController._GuiController__setDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._GuiController__tryToSetupGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._getGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation

### tutorial.loader.GuiController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.clearTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.closeInteractiveHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.getFoundComponentsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.GuiController.getViewTutorialID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.GuiController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProviders)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.playComponentAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, animType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Animation, Equipment and Consumables, User Interface

### tutorial.loader.GuiController.setComponentProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.GuiController.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.setHintsWithClientTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientTriggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.GuiController.setup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.setupViewContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### tutorial.loader.GuiController.showInteractiveHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### tutorial.loader.GuiController.stopComponentAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, animType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.GuiController"
}

**Additional Topics:** Entities and Components, Animation, Equipment and Consumables, User Interface

### tutorial.loader.HintsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_HintsManager__activeHints", 
    "_HintsManager__checkConditions", 
    "_HintsManager__filterByConditionId", 
    "_HintsManager__filterByLimitedUIRule", 
    "_HintsManager__filterConditions", 
    "_HintsManager__getActiveHintIdByItemId", 
    "_HintsManager__hideHint", 
    "_HintsManager__hintsWithClientTriggers", 
    "_HintsManager__loadHintsData", 
    "_HintsManager__onGUIInput", 
    "_HintsManager__onGUILoaded", 
    "_HintsManager__onGlobalConditionValueChanged", 
    "_HintsManager__onImportantHintShowing", 
    "_HintsManager__onItemEnabledChanged", 
    "_HintsManager__onItemFound", 
    "_HintsManager__onItemLost", 
    "_HintsManager__onItemVisibleChanged", 
    "_HintsManager__onSettingsChanged", 
    "_HintsManager__onUpdateTutorialHints", 
    "_HintsManager__postponedHints", 
    "_HintsManager__setTriggeredComponents", 
    "_HintsManager__settingsCore", 
    "_HintsManager__showHint", 
    "_HintsManager__startSettingsListening", 
    "_HintsManager__stopOnceOnlyHint", 
    "_HintsManager__stopSettingsListening", 
    "_HintsManager__tryPushPostponed", 
    "_HintsManager__tutorialLoader", 
    "_HintsManager__updateItemState", 
    "_data", 
    "_gui", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__filterByConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (condition, conditionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__filterByLimitedUIRule

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__filterConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (conditions, filterFunction, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__getActiveHintIdByItemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__hideHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__loadHintsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__onGUIInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### tutorial.loader.HintsManager._HintsManager__onGUILoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__onGlobalConditionValueChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionId, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__onImportantHintShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__onItemEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__onItemFound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__onItemLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__onItemVisibleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.loader.HintsManager._HintsManager__onUpdateTutorialHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__setTriggeredComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.HintsManager._HintsManager__showHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__startSettingsListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.loader.HintsManager._HintsManager__stopOnceOnlyHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, hintID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__stopSettingsListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.loader.HintsManager._HintsManager__tryPushPostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager._HintsManager__updateItemState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.HintsManager.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.HintsManager"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader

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

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ITutorialLoader.hintsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.isTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ITutorialLoader.tutorialID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.ITutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.RunCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "battlesCount", 
    "bonusCompleted", 
    "byRequest", 
    "cache", 
    "canResolveChapterOnStart", 
    "databaseID", 
    "globalFlags", 
    "initialChapter", 
    "isAfterBattle", 
    "isFirstStart", 
    "newbieBattlesCount", 
    "restart"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.ScaleformGuiImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ScaleformGuiImpl__appLoader", 
    "_ScaleformGuiImpl__onBeforeEnterSpace", 
    "_ScaleformGuiImpl__onComponentDisposed", 
    "_ScaleformGuiImpl__onComponentFound", 
    "_ScaleformGuiImpl__onEffectCompleted", 
    "_ScaleformGuiImpl__onProxyCreated", 
    "_ScaleformGuiImpl__onTriggerActivated", 
    "_ScaleformGuiImpl__setProxy", 
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "tutorial.gui.IGuiImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onBeforeEnterSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, viewTutorialId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onProxyCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, triggerId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__setProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl.hideEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl.setDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl.setSystemEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### tutorial.loader.ScaleformGuiImpl.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.loader.ScaleformGuiImpl.showEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### tutorial.loader.ScaleformGuiImpl.supportedViewTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.ScaleformGuiImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### tutorial.loader.SoftException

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

### tutorial.loader.TutorialLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_TutorialLoader__doAutoRun", 
    "_TutorialLoader__doClear", 
    "_TutorialLoader__doRestore", 
    "_TutorialLoader__doRun", 
    "_TutorialLoader__doStop", 
    "_TutorialLoader__doStopHints", 
    "_TutorialLoader__onTutorialStopped", 
    "_TutorialLoader__setDispatcher", 
    "_TutorialLoader__updateConditionalState", 
    "beforeEnterBattle", 
    "beforeEnterLobby", 
    "fini", 
    "goToBattle", 
    "goToBattleLoading", 
    "goToLobby", 
    "goToLogin", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "leaveBattle", 
    "leaveLobby", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "skeletons.tutorial.ITutorialLoader"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader._TutorialLoader__doAutoRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader._TutorialLoader__doClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader._TutorialLoader__doRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### tutorial.loader.TutorialLoader._TutorialLoader__doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader._TutorialLoader__doStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader._TutorialLoader__doStopHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader._TutorialLoader__onTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader._TutorialLoader__setDispatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader._TutorialLoader__updateConditionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.beforeEnterBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### tutorial.loader.TutorialLoader.beforeEnterLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### tutorial.loader.TutorialLoader.goToBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### tutorial.loader.TutorialLoader.goToLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.goToLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.TutorialLoader.hintsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.isTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.leaveBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### tutorial.loader.TutorialLoader.leaveLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.TutorialLoader.tutorialID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.loader.TutorialLoader"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.WulfGuiImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_FORCE_PROXIED_TRIGGERS", 
    "_PROXIED_TRIGGERS", 
    "_SUPPORTED_EFFECTS", 
    "_SUPPORTED_TRIGGERS", 
    "_WulfGuiImpl__onComponentDisposed", 
    "_WulfGuiImpl__onComponentFound", 
    "_WulfGuiImpl__onEffectCompleted", 
    "_WulfGuiImpl__onTriggerActivated", 
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "tutorial.gui.IGuiImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.WulfGuiImpl._WulfGuiImpl__onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.WulfGuiImpl._WulfGuiImpl__onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### tutorial.loader.WulfGuiImpl._WulfGuiImpl__onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.loader.WulfGuiImpl._WulfGuiImpl__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.WulfGuiImpl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.WulfGuiImpl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.WulfGuiImpl.hideEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.loader.WulfGuiImpl.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.WulfGuiImpl.setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.WulfGuiImpl.setDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.WulfGuiImpl.setSystemEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### tutorial.loader.WulfGuiImpl.setTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader.WulfGuiImpl.setViewCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, viewUniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader.WulfGuiImpl.showEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.loader.WulfGuiImpl.supportedViewTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.loader.WulfGuiImpl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### tutorial.loader._BATTLE_DISPATCHER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### tutorial.loader._BATTLE_GUI_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### tutorial.loader._LOBBY_DISPATCHER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "module", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "clazz", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "args", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "tutorial.settings._ClassPath"
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader._LOBBY_GUI_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/tutorial-lobby-gui.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### tutorial.loader._SETTINGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "SALES_TRIGGERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### tutorial.loader._getGuiImplementations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### tutorial.loader._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### tutorial.loader.g_currentVehicle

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

### tutorial.loader.loadDescriptorData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

## Relationships

- tutorial.loader - **IMPORTS** -> tutorial.core (Runtime module namespace reference)
- tutorial.loader - **EXPOSES_RUNTIME_INSTANCE** -> tutorial.settings._ClassPath (Instance found in module global namespace)
- tutorial.loader.ScaleformGuiImpl - **INHERITS** -> tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onProxyCreated (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.isInited (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onBeforeEnterSpace (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.fini (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.clear (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__setProxy (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl.showEffect (Runtime class dictionary)
- tutorial.loader.ScaleformGuiImpl - **DECLARES_METHOD** -> tutorial.loader.ScaleformGuiImpl._ScaleformGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.loader.GlobalStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.loader.GlobalStorage - **DECLARES_METHOD** -> tutorial.loader.GlobalStorage.all (Runtime class dictionary)
- tutorial.loader.GlobalStorage - **DECLARES_METHOD** -> tutorial.loader.GlobalStorage.setValue (Runtime class dictionary)
- tutorial.loader.GlobalStorage - **DECLARES_METHOD** -> tutorial.loader.GlobalStorage.clearFlags (Runtime class dictionary)
- tutorial.loader.GlobalStorage - **DECLARES_METHOD** -> tutorial.loader.GlobalStorage.value (Runtime class dictionary)
- tutorial.loader.GlobalStorage - **DECLARES_METHOD** -> tutorial.loader.GlobalStorage.getValue (Runtime class dictionary)
- tutorial.loader.GlobalStorage - **DECLARES_METHOD** -> tutorial.loader.GlobalStorage.onSetValue (Runtime class dictionary)
- tutorial.loader.GlobalStorage - **DECLARES_METHOD** -> tutorial.loader.GlobalStorage.setFlags (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **INHERITS** -> skeletons.tutorial.ITutorialLoader (Runtime class __bases__)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.leaveBattle (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader._TutorialLoader__onTutorialStopped (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader._TutorialLoader__doAutoRun (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader._TutorialLoader__doStop (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.stop (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.beforeEnterLobby (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.fini (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.TutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.goToLogin (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.TutorialLoader.tutorial (Runtime property descriptor)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.goToBattleLoading (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.refuse (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.TutorialLoader.isRunning (Runtime property descriptor)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader._TutorialLoader__doRestore (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader._TutorialLoader__doClear (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.leaveLobby (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.TutorialLoader.gui (Runtime property descriptor)
- tutorial.loader.TutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.TutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.goToBattle (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.init (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.run (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader._TutorialLoader__doRun (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader._TutorialLoader__doStopHints (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.goToLobby (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader._TutorialLoader__updateConditionalState (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader.beforeEnterBattle (Runtime class dictionary)
- tutorial.loader.TutorialLoader - **DECLARES_METHOD** -> tutorial.loader.TutorialLoader._TutorialLoader__setDispatcher (Runtime class dictionary)
- tutorial.loader.ITutorialLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.loader.ITutorialLoader - **DECLARES_METHOD** -> tutorial.loader.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.loader.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.loader.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.loader.ITutorialLoader - **DECLARES_METHOD** -> tutorial.loader.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.loader.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.loader.ITutorialLoader - **DECLARES_METHOD** -> tutorial.loader.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.loader.ITutorialLoader - **DECLARES_METHOD** -> tutorial.loader.ITutorialLoader.init (Runtime class dictionary)
- tutorial.loader.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.loader.ITutorialLoader - **DECLARES_METHOD** -> tutorial.loader.ITutorialLoader.run (Runtime class dictionary)
- tutorial.loader.ITutorialLoader - **DECLARES_METHOD** -> tutorial.loader.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.loader.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.loader.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial.loader - **IMPORTS** -> tutorial.cache (Runtime module namespace reference)
- tutorial.loader.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- tutorial.loader._SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.loader - **IMPORTS** -> weakref (Runtime module namespace reference)
- tutorial.loader - **IMPORTS** -> logging (Runtime module namespace reference)
- tutorial.loader - **EXPOSES_RUNTIME_INSTANCE** -> tutorial.settings._ClassPath (Instance found in module global namespace)
- tutorial.loader.AppLoaderListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.loader.AppLoaderListener - **DECLARES_METHOD** -> tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceBeforeEnter (Runtime class dictionary)
- tutorial.loader.AppLoaderListener - **DECLARES_METHOD** -> tutorial.loader.AppLoaderListener.start (Runtime class dictionary)
- tutorial.loader.AppLoaderListener - **DECLARES_METHOD** -> tutorial.loader.AppLoaderListener.stop (Runtime class dictionary)
- tutorial.loader.AppLoaderListener - **DECLARES_METHOD** -> tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceLeft (Runtime class dictionary)
- tutorial.loader.AppLoaderListener - **DECLARES_METHOD** -> tutorial.loader.AppLoaderListener._AppLoaderListener__onGUISpaceEntered (Runtime class dictionary)
- tutorial.loader - **IMPORTS** -> tutorial.settings (Runtime module namespace reference)
- tutorial.loader - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- tutorial.loader.GuiController - **INHERITS** -> skeletons.tutorial.IGuiController (Runtime class __bases__)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__onGuiInited (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__onComponentDisposed (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._validate (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__getComponentViewID (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.fini (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.setCriteria (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.playComponentAnimation (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.setupViewContextHints (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__setDescriptions (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__setEnabled (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.clearTriggers (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__onTriggerActivated (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__getClientTrigger (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__doSetComponentProps (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.init (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__addImplsListeners (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__removeImplsListeners (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__tryToSetupGui (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.setComponentProps (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.setTriggers (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.setHintsWithClientTriggers (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.setViewCriteria (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.closeInteractiveHint (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.showInteractiveHint (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__onComponentFound (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__onEffectCompleted (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.getFoundComponentsIDs (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__doShowEffect (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.stopComponentAnimation (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.getViewTutorialID (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.setup (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__doHideEffect (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._getGui (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController.clear (Runtime class dictionary)
- tutorial.loader.GuiController - **DECLARES_METHOD** -> tutorial.loader.GuiController._GuiController__setTriggers (Runtime class dictionary)
- tutorial.loader - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.loader.HintsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onGUILoaded (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onItemFound (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager.stop (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onImportantHintShowing (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__hideHint (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__stopSettingsListening (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__showHint (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__filterByLimitedUIRule (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__checkConditions (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__startSettingsListening (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__updateItemState (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onItemLost (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__loadHintsData (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__stopOnceOnlyHint (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onItemVisibleChanged (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onGUIInput (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__tryPushPostponed (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__getActiveHintIdByItemId (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onSettingsChanged (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__filterConditions (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onUpdateTutorialHints (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager.start (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__filterByConditionId (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onItemEnabledChanged (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__onGlobalConditionValueChanged (Runtime class dictionary)
- tutorial.loader.HintsManager - **DECLARES_METHOD** -> tutorial.loader.HintsManager._HintsManager__setTriggeredComponents (Runtime class dictionary)
- tutorial.loader - **IMPORTS** -> typing (Runtime module namespace reference)
- tutorial.loader.WulfGuiImpl - **INHERITS** -> tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.fini (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl._WulfGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl._WulfGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.clear (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl._WulfGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl._WulfGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.isInited (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.loader.WulfGuiImpl - **DECLARES_METHOD** -> tutorial.loader.WulfGuiImpl.showEffect (Runtime class dictionary)
- tutorial.loader - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- tutorial.loader.RunCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.loader - **IMPORTS** -> BigWorld (Runtime module namespace reference)