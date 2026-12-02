# fun_random.gui.game_control.awards_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/fun_random.gui.game_control.awards_controller
- **Objects:** 31
- **Updated:** 2026-12-02 10:59:27

## Objects

### fun_random.gui.game_control.awards_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/game_control/awards_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "FEP_CATEGORY", 
    "FunProgressionQuestsHandler", 
    "FunProgressionWatcher", 
    "FunRandomLootBoxAutoOpenHandler", 
    "FunRandomLootBoxTypes", 
    "ISystemMessages", 
    "SCH_CLIENT_MSG_TYPE", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "_getMessage", 
    "absolute_import", 
    "dependency", 
    "getMergedCompensatedBonuses", 
    "showFunRandomLootBoxAwardWindow", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.awards_controller.FEP_CATEGORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEPLootBoxes

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CLIENT_MSG_TYPE", 
    "_FunProgressionQuestsHandler__systemMessages", 
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted", 
    "_FunRandomLootBoxAutoOpenHandler__showAward", 
    "_FunRandomLootBoxAutoOpenHandler__systemMessages", 
    "_showAward", 
    "fini"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "LEGENDARY", 
    "ORDERED", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.awards_controller.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.game_control.awards_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.game_control.awards_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.game_control.awards_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.game_control.awards_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### fun_random.gui.game_control.awards_controller.ServiceChannelHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_needToShowAward", 
    "eventsCache", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.game_control.AwardController.AwardHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.awards_controller.ServiceChannelHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.awards_controller.ServiceChannelHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.awards_controller.ServiceChannelHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.awards_controller.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.awards_controller._getMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.awards_controller.getMergedCompensatedBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardsDicts)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.awards_controller.showFunRandomLootBoxAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.game_control.awards_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler.fini (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__showAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._showAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.ServiceChannelHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.ServiceChannelHandler.fini (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ServiceChannelHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ServiceChannelHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.ServiceChannelHandler.init (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.ISystemMessages.init (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ISystemMessages - **DECLARES_PROPERTY** -> fun_random.gui.game_control.awards_controller.ISystemMessages.proto (Runtime property descriptor)
- fun_random.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.ISystemMessages.destroy (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler._showAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler._needToShowAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)