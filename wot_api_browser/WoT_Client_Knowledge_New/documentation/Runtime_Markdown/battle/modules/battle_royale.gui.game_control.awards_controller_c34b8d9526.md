# battle_royale.gui.game_control.awards_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.game_control.awards_controller
- **Objects:** 15
- **Updated:** 2026-12-02 10:57:36

## Objects

### battle_royale.gui.game_control.awards_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/game_control/awards_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BRProgressionStageHandler", 
    "ISystemMessages", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "_getMessage", 
    "absolute_import", 
    "dependency", 
    "showAwardsView"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BRProgressionStageHandler__systemMessages", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.awards_controller.ISystemMessages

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.gui.game_control.awards_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.awards_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.gui.game_control.awards_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.gui.game_control.awards_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.gui.game_control.awards_controller.ServiceChannelHandler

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.awards_controller.ServiceChannelHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ServiceChannelHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.awards_controller.ServiceChannelHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ServiceChannelHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.awards_controller.ServiceChannelHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ServiceChannelHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.awards_controller._getMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.awards_controller.showAwardsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- battle_royale.gui.game_control.awards_controller.ServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- battle_royale.gui.game_control.awards_controller.ServiceChannelHandler - **DECLARES_METHOD** -> battle_royale.gui.game_control.awards_controller.ServiceChannelHandler.fini (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ServiceChannelHandler - **DECLARES_METHOD** -> battle_royale.gui.game_control.awards_controller.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ServiceChannelHandler - **DECLARES_METHOD** -> battle_royale.gui.game_control.awards_controller.ServiceChannelHandler.init (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.game_control.awards_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> battle_royale.gui.game_control.awards_controller.ISystemMessages.init (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ISystemMessages - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.awards_controller.ISystemMessages.proto (Runtime property descriptor)
- battle_royale.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> battle_royale.gui.game_control.awards_controller.ISystemMessages.destroy (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> battle_royale.gui.game_control.awards_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> battle_royale.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler - **DECLARES_METHOD** -> battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler._showAward (Runtime class dictionary)