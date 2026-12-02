# tutorial.hints_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.hints_manager
- **Objects:** 122
- **Updated:** 2026-12-02 11:23:10

## Objects

### tutorial.hints_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/hints_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ClientTriggers", 
    "FunctionalConditions", 
    "GlobalStorage", 
    "HINT_SHOWN_STATUS", 
    "HintProps", 
    "HintsManager", 
    "HintsParser", 
    "HintsProxy", 
    "ISettingsCore", 
    "ITutorialLoader", 
    "OnceOnlyHints", 
    "_DESCRIPTOR_PATH", 
    "_MAX_ACTIVE_HINTS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "listitems", 
    "logging", 
    "settings", 
    "viewitems", 
    "viewkeys"
  ]
}

### tutorial.hints_manager.ClientTriggers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "addActiveHint", 
    "checkState", 
    "clear", 
    "getNeededStates", 
    "getNeededTriggersForComponent", 
    "isStateChanged", 
    "removeActiveHint", 
    "removeActiveHints", 
    "setStates", 
    "updateRealState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.ClientTriggers.addActiveHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.ClientTriggers.checkState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.ClientTriggers.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.ClientTriggers.getNeededStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.ClientTriggers.getNeededTriggersForComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### tutorial.hints_manager.ClientTriggers.isStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.ClientTriggers.removeActiveHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.ClientTriggers.removeActiveHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.ClientTriggers.setStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.ClientTriggers.updateRealState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ClientTriggers"
}

**Additional Topics:** Client-Server Communication

### tutorial.hints_manager.FunctionalConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "allConditionsOk", 
    "evaluateWithAND", 
    "evaluateWithOR", 
    "isConditionActive"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.hints_manager.FunctionalConditions.allConditionsOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.FunctionalConditions"
}

### tutorial.hints_manager.FunctionalConditions.evaluateWithAND

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.FunctionalConditions"
}

### tutorial.hints_manager.FunctionalConditions.evaluateWithOR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.FunctionalConditions"
}

### tutorial.hints_manager.FunctionalConditions.isConditionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.FunctionalConditions"
}

### tutorial.hints_manager.GlobalStorage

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

### tutorial.hints_manager.GlobalStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.GlobalStorage"
}

### tutorial.hints_manager.GlobalStorage.clearFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.GlobalStorage"
}

### tutorial.hints_manager.GlobalStorage.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attribute)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.GlobalStorage"
}

### tutorial.hints_manager.GlobalStorage.onSetValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.GlobalStorage"
}

### tutorial.hints_manager.GlobalStorage.setFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.GlobalStorage"
}

### tutorial.hints_manager.GlobalStorage.setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.GlobalStorage"
}

### tutorial.hints_manager.GlobalStorage.value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.GlobalStorage"
}

### tutorial.hints_manager.HINT_SHOWN_STATUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tutorial.hints_manager.HintProps

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HintProps(uniqueID, hintID, itemID, text, hasBox, arrow, padding, updateRuntime, hideImmediately, checkViewArea)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "arrow", 
    "checkViewArea", 
    "hasBox", 
    "hideImmediately", 
    "hintID", 
    "itemID", 
    "padding", 
    "text", 
    "uniqueID", 
    "updateRuntime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### tutorial.hints_manager.HintProps._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HintProps object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HintProps object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.arrow

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.checkViewArea

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

**Additional Topics:** User Interface

### tutorial.hints_manager.HintProps.hasBox

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.hideImmediately

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.hintID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.itemID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.padding

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.text

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

**Additional Topics:** Localization and Text

### tutorial.hints_manager.HintProps.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintProps.updateRuntime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.HintProps"
}

### tutorial.hints_manager.HintsManager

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

### tutorial.hints_manager.HintsManager._HintsManager__checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__filterByConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (condition, conditionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__filterByLimitedUIRule

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__filterConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (conditions, filterFunction, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__getActiveHintIdByItemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__hideHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__loadHintsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__onGUIInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

**Additional Topics:** Controls and Input

### tutorial.hints_manager.HintsManager._HintsManager__onGUILoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__onGlobalConditionValueChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionId, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__onImportantHintShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__onItemEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__onItemFound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__onItemLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__onItemVisibleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.HintsManager._HintsManager__onUpdateTutorialHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__setTriggeredComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

**Additional Topics:** Entities and Components, User Interface

### tutorial.hints_manager.HintsManager._HintsManager__showHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__startSettingsListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.HintsManager._HintsManager__stopOnceOnlyHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, hintID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__stopSettingsListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.HintsManager._HintsManager__tryPushPostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager._HintsManager__updateItemState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsManager.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsManager"
}

### tutorial.hints_manager.HintsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.hints_manager.HintsParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath, excludedHints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsParser"
}

### tutorial.hints_manager.HintsProxy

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

### tutorial.hints_manager.HintsProxy._HintsProxy__load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onAppInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onImportantHintShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onItemFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onItemLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy._HintsProxy__onUpdateTutorialHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy.hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.HintsProxy.showHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.HintsProxy"
}

### tutorial.hints_manager.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### tutorial.hints_manager.ITutorialLoader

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

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### tutorial.hints_manager.ITutorialLoader.hintsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.isTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.ITutorialLoader.tutorialID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.hints_manager.ITutorialLoader"
}

**Additional Topics:** Crew and Skills

### tutorial.hints_manager.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### tutorial.hints_manager._DESCRIPTOR_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/tutorial_docs/once-only-hints.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Python API and Object Model, XML and Game Configuration

### tutorial.hints_manager._MAX_ACTIVE_HINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tutorial.hints_manager._logger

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

**Additional Topics:** Logging and Diagnostics

### tutorial.hints_manager.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.hints_manager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### tutorial.hints_manager.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- tutorial.hints_manager.GlobalStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.GlobalStorage - **DECLARES_METHOD** -> tutorial.hints_manager.GlobalStorage.all (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage - **DECLARES_METHOD** -> tutorial.hints_manager.GlobalStorage.setValue (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage - **DECLARES_METHOD** -> tutorial.hints_manager.GlobalStorage.clearFlags (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage - **DECLARES_METHOD** -> tutorial.hints_manager.GlobalStorage.value (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage - **DECLARES_METHOD** -> tutorial.hints_manager.GlobalStorage.getValue (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage - **DECLARES_METHOD** -> tutorial.hints_manager.GlobalStorage.onSetValue (Runtime class dictionary)
- tutorial.hints_manager.GlobalStorage - **DECLARES_METHOD** -> tutorial.hints_manager.GlobalStorage.setFlags (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_METHOD** -> tutorial.hints_manager.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.hints_manager.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.hints_manager.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_METHOD** -> tutorial.hints_manager.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.hints_manager.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_METHOD** -> tutorial.hints_manager.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_METHOD** -> tutorial.hints_manager.ITutorialLoader.init (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.hints_manager.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_METHOD** -> tutorial.hints_manager.ITutorialLoader.run (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_METHOD** -> tutorial.hints_manager.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.hints_manager.ITutorialLoader - **DECLARES_PROPERTY** -> tutorial.hints_manager.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial.hints_manager.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- tutorial.hints_manager.HintProps - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.itemID (Runtime property descriptor)
- tutorial.hints_manager.HintProps - **DECLARES_METHOD** -> tutorial.hints_manager.HintProps._make (Runtime class dictionary)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.text (Runtime property descriptor)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.hasBox (Runtime property descriptor)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.padding (Runtime property descriptor)
- tutorial.hints_manager.HintProps - **DECLARES_METHOD** -> tutorial.hints_manager.HintProps._replace (Runtime class dictionary)
- tutorial.hints_manager.HintProps - **DECLARES_METHOD** -> tutorial.hints_manager.HintProps._asdict (Runtime class dictionary)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.uniqueID (Runtime property descriptor)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.hideImmediately (Runtime property descriptor)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.hintID (Runtime property descriptor)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.updateRuntime (Runtime property descriptor)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.arrow (Runtime property descriptor)
- tutorial.hints_manager.HintProps - **DECLARES_PROPERTY** -> tutorial.hints_manager.HintProps.checkViewArea (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.clearStorages (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.hints_manager.ISettingsCore.isReady (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.revertSettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.applySetting (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.fini (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.applyStorages (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.hints_manager.ISettingsCore.interfaceScale (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.packSettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.clear (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.hints_manager.ISettingsCore.serverSettings (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.init (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.previewSetting (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.getSetting (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.hints_manager.ISettingsCore.storages (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore - **DECLARES_PROPERTY** -> tutorial.hints_manager.ISettingsCore.options (Runtime property descriptor)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.applySettings (Runtime class dictionary)
- tutorial.hints_manager.ISettingsCore - **DECLARES_METHOD** -> tutorial.hints_manager.ISettingsCore.confirmChanges (Runtime class dictionary)
- tutorial.hints_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- tutorial.hints_manager - **IMPORTS** -> tutorial.settings (Runtime module namespace reference)
- tutorial.hints_manager.FunctionalConditions - **INHERITS** -> tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.hints_manager.FunctionalConditions - **DECLARES_METHOD** -> tutorial.hints_manager.FunctionalConditions.evaluateWithOR (Runtime class dictionary)
- tutorial.hints_manager.FunctionalConditions - **DECLARES_METHOD** -> tutorial.hints_manager.FunctionalConditions.allConditionsOk (Runtime class dictionary)
- tutorial.hints_manager.FunctionalConditions - **DECLARES_METHOD** -> tutorial.hints_manager.FunctionalConditions.evaluateWithAND (Runtime class dictionary)
- tutorial.hints_manager.FunctionalConditions - **DECLARES_METHOD** -> tutorial.hints_manager.FunctionalConditions.isConditionActive (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.removeActiveHint (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.getNeededTriggersForComponent (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.clear (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.addActiveHint (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.getNeededStates (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.updateRealState (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.checkState (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.setStates (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.removeActiveHints (Runtime class dictionary)
- tutorial.hints_manager.ClientTriggers - **DECLARES_METHOD** -> tutorial.hints_manager.ClientTriggers.isStateChanged (Runtime class dictionary)
- tutorial.hints_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.hints_manager.HintsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onGUILoaded (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onItemFound (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager.stop (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onImportantHintShowing (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__hideHint (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__stopSettingsListening (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__showHint (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__filterByLimitedUIRule (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__checkConditions (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__startSettingsListening (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__updateItemState (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onItemLost (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__loadHintsData (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__stopOnceOnlyHint (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onItemVisibleChanged (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onGUIInput (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__tryPushPostponed (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__getActiveHintIdByItemId (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onSettingsChanged (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__filterConditions (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onUpdateTutorialHints (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager.start (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__filterByConditionId (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onItemEnabledChanged (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__onGlobalConditionValueChanged (Runtime class dictionary)
- tutorial.hints_manager.HintsManager - **DECLARES_METHOD** -> tutorial.hints_manager.HintsManager._HintsManager__setTriggeredComponents (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **INHERITS** -> tutorial.gui.Scaleform.lobby.proxy.SfLobbyProxy (Runtime class __bases__)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy._HintsProxy__onAppInitialized (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy._HintsProxy__onItemFound (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy.hideHint (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy.showHint (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy.fini (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy.init (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy._HintsProxy__onTriggerActivated (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy._HintsProxy__onItemLost (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy._HintsProxy__load (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy._HintsProxy__onUpdateTutorialHints (Runtime class dictionary)
- tutorial.hints_manager.HintsProxy - **DECLARES_METHOD** -> tutorial.hints_manager.HintsProxy._HintsProxy__onImportantHintShowing (Runtime class dictionary)
- tutorial.hints_manager.HintsParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.hints_manager.HintsParser - **DECLARES_METHOD** -> tutorial.hints_manager.HintsParser.parse (Runtime class dictionary)
- tutorial.hints_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)