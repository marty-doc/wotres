# gui.prb_control.entities.e_sport.unit.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/gui.prb_control.entities.e_sport.unit.entity
- **Objects:** 270
- **Updated:** 2026-12-02 11:15:20

## Objects

### gui.prb_control.entities.e_sport.unit.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/e_sport/unit/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettings", 
    "ESportActionsHandler", 
    "ESportBrowserEntity", 
    "ESportBrowserEntryPoint", 
    "ESportEntity", 
    "ESportEntryPoint", 
    "ESportIntroEntity", 
    "ESportIntroEntry", 
    "FUNCTIONAL_FLAG", 
    "IUnitIntroListener", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "REQ_CRITERIA", 
    "SELECTED_INTRO_VEHICLES_FIELD", 
    "SelectResult", 
    "UnitAutoSearchHandler", 
    "UnitBrowserEntity", 
    "UnitBrowserEntryPoint", 
    "UnitEntity", 
    "UnitEntryPoint", 
    "UnitIntroEntity", 
    "UnitIntroEntryPoint", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "prb_getters", 
    "settings"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.prb_control.entities.e_sport.unit.entity.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ESportActionsHandler__onKickedFromQueue", 
    "clear", 
    "execute", 
    "executeInit", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler._ESportActionsHandler__onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getUnit", 
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "getIntroType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._getUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._loadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._unloadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity.getIntroType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createActionsHandler"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "acceptSearch", 
    "declineSearch", 
    "doAutoSearch", 
    "doSelectAction", 
    "fini", 
    "getSelectedVehicles", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "resetPlayerState", 
    "setSelectedVehicles"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitIntroEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._loadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._unloadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.acceptSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.declineSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.doAutoSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.getSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.setSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onUnitAutoSearchFinished", 
    "onUnitAutoSearchStarted", 
    "onUnitAutoSearchSuccess", 
    "onUnitBrowserErrorReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, acceptDelta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitBrowserErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.e_sport.unit.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.SELECTED_INTRO_VEHICLES_FIELD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

selectedIntroVehicles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.e_sport.unit.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.e_sport.unit.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "accept", 
    "decline", 
    "fini", 
    "getAcceptDelta", 
    "getTimeLeftInSearch", 
    "init", 
    "initEvents", 
    "isInSearch", 
    "start", 
    "stop", 
    "unitBrowser_onErrorReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.accept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.decline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.getAcceptDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, acceptDeadlineUTC)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.getTimeLeftInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.unitBrowser_onErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "canKeepMode", 
    "getBrowser", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 100, 
  "attribute_names": [
    "_addClientUnitListeners", 
    "_assign", 
    "_buildPermissions", 
    "_clearVehicle", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createRequestProcessor", 
    "_createRosterSettings", 
    "_createVehicelsWatcher", 
    "_doStartBattleRequest", 
    "_doStopBattleRequest", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getTimeLeftInIdle", 
    "_isInCoolDown", 
    "_reassign", 
    "_removeClientUnitListeners", 
    "_resetPlayerReadiness", 
    "_setReady", 
    "_setVehicle", 
    "_switchActionsValidator", 
    "_switchRosterSettings", 
    "_unassign", 
    "addListener", 
    "assign", 
    "changeComment", 
    "changeDivision", 
    "changeOpened", 
    "closeSlot", 
    "doAction", 
    "doAutoSearch", 
    "doBattleQueue", 
    "doLeadershipNotificationShown", 
    "exitFromQueue", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getConfirmDialogMeta", 
    "getCooldownTime", 
    "getExtra", 
    "getFlags", 
    "getID", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getStats", 
    "getUnit", 
    "getVehiclesInfo", 
    "giveLeadership", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "invite", 
    "isDynamic", 
    "isInQueue", 
    "isPlayerJoined", 
    "isVehiclesReadyToBattle", 
    "kick", 
    "leave", 
    "lock", 
    "rejoin", 
    "resetPlayerReadiness", 
    "resetPlayerState", 
    "restore", 
    "setPlayerReady", 
    "setReserve", 
    "setRostersSlots", 
    "setVehicle", 
    "setVehicleList", 
    "showGUI", 
    "togglePlayerReadyAction", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerAdded", 
    "unit_onUnitPlayerInfoChanged", 
    "unit_onUnitPlayerProfileVehicleChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitPlayerVehDictChanged", 
    "unit_onUnitPlayersListChanged", 
    "unit_onUnitReadyMaskChanged", 
    "unit_onUnitRosterChanged", 
    "unit_onUnitSearchFlagsChanged", 
    "unit_onUnitSettingChanged", 
    "unit_onUnitSizeChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._addClientUnitListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._clearVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createCooldownManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createRequestProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createVehicelsWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._doStartBattleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, flags, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._doStopBattleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getRequestHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getRequestProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getTimeLeftInIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._reassign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._removeClientUnitListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._resetPlayerReadiness

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._setReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._switchActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._switchRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity._unassign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeDivision

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeOpened

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.closeSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doAutoSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doLeadershipNotificationShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCandidates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCensoredComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getExtra

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getFlags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getMembers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPlayers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getReadyStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getRoster

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getRosterType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getShowLeadershipNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getSlotState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.giveLeadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.invite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isVehiclesReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.kick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.lock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.resetPlayerReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setRostersSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setVehicleList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevFlags, nextFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMask, nextMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.UnitEntity.validateLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_doCreate", 
    "create", 
    "join", 
    "select", 
    "setAccountsToInvite"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.setAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prb_control.entities.e_sport.unit.entity.UnitIntroEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.UnitIntroEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.entity.g_currentVehicle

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.e_sport.unit.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.e_sport.unit.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._showWindow (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._getUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntry - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.e_sport.unit.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.e_sport.unit.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.getBrowser (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.decline (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.isInSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.initEvents (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.stop (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.accept (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.unitBrowser_onErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.getAcceptDelta (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitAutoSearchHandler.getTimeLeftInSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitIntroEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitBrowserErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchStarted (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchSuccess (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.IUnitIntroListener.onUnitAutoSearchFinished (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setRostersSlots (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setVehicleList (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getReadyStates (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._reassign (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getSlotState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isDynamic (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.kick (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCooldownTime (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.invite (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getExtra (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._assign (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._clearVehicle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setReserve (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getStats (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.giveLeadership (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getComment (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeComment (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCensoredComment (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.changeDivision (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getFlags (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.lock (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._switchActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getMembers (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getRoster (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.closeSlot (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getRosterType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._setReady (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.addListener (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._unassign (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.validateLevels (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._switchRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._setVehicle (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.entity - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.showGUI (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler._ESportActionsHandler__onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.declineSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._showWindow (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.getSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.acceptSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.setSelectedVehicles (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.ESportIntroEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitBrowserEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.UnitIntroEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNotifications (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setManualData (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings._getValue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setCounters (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFavorites (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearCache (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getCounters (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setNotifications (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings._readSection (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings._readUserSection (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getFilter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.rebindKey (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.convert (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setFavorites (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setFilter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getManualData (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings._setValue (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.entity.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)