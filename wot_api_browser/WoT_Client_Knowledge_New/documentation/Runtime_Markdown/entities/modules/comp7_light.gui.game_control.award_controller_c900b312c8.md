# comp7_light.gui.game_control.award_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/comp7_light.gui.game_control.award_controller
- **Objects:** 25
- **Updated:** 2026-12-02 10:58:37

## Objects

### comp7_light.gui.game_control.award_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/game_control/award_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Comp7LightProgressionStageHandler", 
    "Comp7LightPunishWindowHandler", 
    "ISystemMessages", 
    "PunishWindowHandler", 
    "SCH_CLIENT_MSG_TYPE", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "absolute_import", 
    "dependency", 
    "showBattleQuestAwardsWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CLIENT_MSG_TYPE", 
    "_Comp7LightProgressionStageHandler__systemMessages", 
    "_getMessage", 
    "_showAward", 
    "_showMessages"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._showMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.PunishWindowHandler"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler.channelType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7_light.gui.game_control.award_controller.ISystemMessages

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

### comp7_light.gui.game_control.award_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### comp7_light.gui.game_control.award_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### comp7_light.gui.game_control.award_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### comp7_light.gui.game_control.award_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### comp7_light.gui.game_control.award_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### comp7_light.gui.game_control.award_controller.PunishWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PunishWindowHandler__notificationMgr", 
    "_showAward", 
    "_showBanWindow", 
    "_showPenaltyWindow", 
    "_showWarningWindow", 
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7_light.gui.game_control.award_controller.PunishWindowHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7_light.gui.game_control.award_controller.PunishWindowHandler._showBanWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaTimeStr, banDurationStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7_light.gui.game_control.award_controller.PunishWindowHandler._showPenaltyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7_light.gui.game_control.award_controller.PunishWindowHandler._showWarningWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### comp7_light.gui.game_control.award_controller.PunishWindowHandler.channelType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### comp7_light.gui.game_control.award_controller.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### comp7_light.gui.game_control.award_controller.ServiceChannelHandler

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

### comp7_light.gui.game_control.award_controller.ServiceChannelHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.award_controller.ServiceChannelHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.award_controller.ServiceChannelHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.game_control.award_controller.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.game_control.award_controller.showBattleQuestAwardsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Missions and Objectives

## Relationships

- comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler - **INHERITS** -> gui.game_control.AwardController.PunishWindowHandler (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler.channelType (Runtime property descriptor)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.PunishWindowHandler._showWarningWindow (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.PunishWindowHandler._showBanWindow (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.PunishWindowHandler._showAward (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.PunishWindowHandler._showPenaltyWindow (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.award_controller.PunishWindowHandler.channelType (Runtime property descriptor)
- comp7_light.gui.game_control.award_controller.ServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.ServiceChannelHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.ServiceChannelHandler.fini (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ServiceChannelHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ServiceChannelHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.ServiceChannelHandler.init (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.game_control.award_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.ISystemMessages - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.ISystemMessages.init (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ISystemMessages - **DECLARES_PROPERTY** -> comp7_light.gui.game_control.award_controller.ISystemMessages.proto (Runtime property descriptor)
- comp7_light.gui.game_control.award_controller.ISystemMessages - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.ISystemMessages.destroy (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ISystemMessages - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ISystemMessages - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._getMessage (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._showAward (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler - **DECLARES_METHOD** -> comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._showMessages (Runtime class dictionary)