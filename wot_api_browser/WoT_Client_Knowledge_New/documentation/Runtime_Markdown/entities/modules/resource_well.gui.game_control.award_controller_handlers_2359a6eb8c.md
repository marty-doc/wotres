# resource_well.gui.game_control.award_controller_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/resource_well.gui.game_control.award_controller_handlers
- **Objects:** 10
- **Updated:** 2026-12-02 11:22:35

## Objects

### resource_well.gui.game_control.award_controller_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/game_control/award_controller_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ResourceWellRewardHandler", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "showResourceWellAwardWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.award_controller_handlers._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### resource_well.gui.game_control.award_controller_handlers.showResourceWellAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

## Relationships

- resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler.fini (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler.init (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers - **IMPORTS** -> logging (Runtime module namespace reference)
- resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler._showAward (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler - **DECLARES_METHOD** -> resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler._needToShowAward (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)