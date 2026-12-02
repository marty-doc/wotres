# fun_random.gui.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.game_control
- **Objects:** 11
- **Updated:** 2026-12-02 10:59:27

## Objects

### fun_random.gui.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/game_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FunProgressionQuestsHandler", 
    "FunRandomLootBoxAutoOpenHandler", 
    "absolute_import", 
    "awards_controller", 
    "fun_random_controller", 
    "registerAwardControllerHandler", 
    "registerFunRandomAwardControllers"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.game_control.FunProgressionQuestsHandler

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.game_control.FunProgressionQuestsHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.FunProgressionQuestsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.game_control.FunProgressionQuestsHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.FunProgressionQuestsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler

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

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.game_control.registerAwardControllerHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### fun_random.gui.game_control.registerFunRandomAwardControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler.fini (Runtime class dictionary)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted (Runtime class dictionary)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__showAward (Runtime class dictionary)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._showAward (Runtime class dictionary)
- fun_random.gui.game_control - **IMPORTS** -> fun_random.gui.game_control.awards_controller (Runtime module namespace reference)
- fun_random.gui.game_control - **IMPORTS** -> fun_random.gui.game_control.fun_random_controller (Runtime module namespace reference)
- fun_random.gui.game_control.FunProgressionQuestsHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- fun_random.gui.game_control.FunProgressionQuestsHandler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.game_control.FunProgressionQuestsHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.FunProgressionQuestsHandler._showAward (Runtime class dictionary)
- fun_random.gui.game_control.FunProgressionQuestsHandler - **DECLARES_METHOD** -> fun_random.gui.game_control.FunProgressionQuestsHandler._needToShowAward (Runtime class dictionary)