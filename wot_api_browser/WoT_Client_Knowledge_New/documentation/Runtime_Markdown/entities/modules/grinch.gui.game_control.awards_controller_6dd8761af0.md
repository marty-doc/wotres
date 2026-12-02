# grinch.gui.game_control.awards_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/grinch.gui.game_control.awards_controller
- **Objects:** 26
- **Updated:** 2026-12-02 11:00:24

## Objects

### grinch.gui.game_control.awards_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/game_control/awards_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "GrinchPunishWindowHandler", 
    "GrinchRewardsHandler", 
    "ISystemMessages", 
    "MultiTypeServiceChannelHandler", 
    "PunishWindowHandler", 
    "SCH_CLIENT_MSG_TYPE", 
    "SYS_MESSAGE_TYPE", 
    "_getMessage", 
    "absolute_import", 
    "dependency", 
    "isGrinchRandom", 
    "isGrinchWeekendQuestID", 
    "isSpecialQuestQuest"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler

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

### grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler.channelType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### grinch.gui.game_control.awards_controller.GrinchRewardsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CLIENT_MSG_TYPE", 
    "_GrinchRewardsHandler__systemMessages", 
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.game_control.awards_controller.GrinchRewardsHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.GrinchRewardsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.game_control.awards_controller.GrinchRewardsHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.GrinchRewardsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.game_control.awards_controller.ISystemMessages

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

### grinch.gui.game_control.awards_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.awards_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.awards_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.awards_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.game_control.awards_controller.PunishWindowHandler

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

### grinch.gui.game_control.awards_controller.PunishWindowHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### grinch.gui.game_control.awards_controller.PunishWindowHandler._showBanWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaTimeStr, banDurationStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### grinch.gui.game_control.awards_controller.PunishWindowHandler._showPenaltyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### grinch.gui.game_control.awards_controller.PunishWindowHandler._showWarningWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### grinch.gui.game_control.awards_controller.PunishWindowHandler.channelType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### grinch.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### grinch.gui.game_control.awards_controller._getMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.awards_controller.isGrinchRandom

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.awards_controller.isGrinchWeekendQuestID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### grinch.gui.game_control.awards_controller.isSpecialQuestQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler - **INHERITS** -> gui.game_control.AwardController.PunishWindowHandler (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler - **DECLARES_PROPERTY** -> grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler.channelType (Runtime property descriptor)
- grinch.gui.game_control.awards_controller.PunishWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.PunishWindowHandler - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.PunishWindowHandler._showWarningWindow (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.PunishWindowHandler - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.PunishWindowHandler._showBanWindow (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.PunishWindowHandler - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.PunishWindowHandler._showAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.PunishWindowHandler - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.PunishWindowHandler._showPenaltyWindow (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.PunishWindowHandler - **DECLARES_PROPERTY** -> grinch.gui.game_control.awards_controller.PunishWindowHandler.channelType (Runtime property descriptor)
- grinch.gui.game_control.awards_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.game_control.awards_controller.GrinchRewardsHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.GrinchRewardsHandler - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.GrinchRewardsHandler._showAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.GrinchRewardsHandler - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.GrinchRewardsHandler._needToShowAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler._showAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler._needToShowAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.ISystemMessages.init (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.ISystemMessages - **DECLARES_PROPERTY** -> grinch.gui.game_control.awards_controller.ISystemMessages.proto (Runtime property descriptor)
- grinch.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.ISystemMessages.destroy (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)