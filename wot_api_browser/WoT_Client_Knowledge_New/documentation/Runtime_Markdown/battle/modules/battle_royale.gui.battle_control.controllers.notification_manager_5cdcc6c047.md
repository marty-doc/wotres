# battle_royale.gui.battle_control.controllers.notification_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.notification_manager
- **Objects:** 66
- **Updated:** 2026-12-02 10:57:35

## Objects

### battle_royale.gui.battle_control.controllers.notification_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "DeleteMsgTypeMapping", 
    "Event", 
    "INotificationHandler", 
    "INotificationManagerListener", 
    "IntEnum", 
    "InvalidMessageTypeRange", 
    "MessageType", 
    "NotificationManager", 
    "RespawnHandler", 
    "RespawnMessage", 
    "UpgradeHandler", 
    "absolute_import", 
    "allMessageTypes", 
    "logger", 
    "logging", 
    "round_py2_style_int", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.notification_manager.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "checkOtherHandlers", 
    "tryToProceed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler.checkOtherHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler.tryToProceed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificationManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener.addNotificationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationManager)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.IntEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.IntEnum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.battle_control.controllers.notification_manager.MessageType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "allyInBattleMsg", 
    "allyRespawnedMessage", 
    "pickUpSphereMsg", 
    "respActivatedMsg", 
    "respFinishedMsg", 
    "respNotAvailableMsg", 
    "respNotAvailableSoonMsg", 
    "stayInCoverMsg", 
    "vehicleDeadMsg"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.MessageType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.MessageType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "RESPAWN_ADDITIONAL_DELAY", 
    "RESPAWN_FAST_SHOW_TIME", 
    "addRespawnMessage", 
    "addRespawnPanel", 
    "addUpgradePanelHandler", 
    "clearQueue", 
    "fini", 
    "handlersList", 
    "onHandlerRealised", 
    "setCurrentHandler", 
    "setUpgradeVisibility", 
    "update", 
    "updateHandlersDependencies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addRespawnMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addRespawnPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, panel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addUpgradePanelHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlerMethod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.clearQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.handlersList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.onHandlerRealised

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.setCurrentHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.setUpgradeVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.updateHandlersDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "RESPAWN_ADDITIONAL_DELAY", 
    "RESPAWN_FAST_SHOW_TIME", 
    "_RespawnHandler__deleteMessageFromQueue", 
    "_RespawnHandler__getValidMessage", 
    "_RespawnHandler__upgradeHideTimeout", 
    "addMessage", 
    "addMessageToQueues", 
    "checkOtherHandlers", 
    "clearAll", 
    "hasMessage", 
    "onMessageHide", 
    "send", 
    "tryToProceed", 
    "update", 
    "updateQueues"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__deleteMessageFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (queue, deleteMsgTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__getValidMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__upgradeHideTimeout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.addMessageToQueues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMsg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.checkOtherHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.clearAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.hasMessage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.onMessageHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.tryToProceed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.updateQueues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_RespawnMessage__hide", 
    "_RespawnMessage__onDelayFinished", 
    "_RespawnMessage__setMsgCallback", 
    "_RespawnMessage__startDelayTimer", 
    "_RespawnMessage__startPostDelayTimer", 
    "_RespawnMessage__stopByCallback", 
    "_RespawnMessage__tick", 
    "_calculate", 
    "sendMessage", 
    "setHideCallback", 
    "stop", 
    "timeLeft", 
    "updateTime"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__onDelayFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__setMsgCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__startDelayTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__startPostDelayTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__stopByCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._calculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, panel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.setHideCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hideCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Entities and Components, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.updateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isUpgradeVisible", 
    "setState", 
    "tryToProceed", 
    "update"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.isUpgradeVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.tryToProceed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.battle_control.controllers.notification_manager.logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.gui.battle_control.controllers.notification_manager.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.timeLeft (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__setMsgCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._calculate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.updateTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__hide (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__onDelayFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.setHideCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__startPostDelayTimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__startDelayTimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.sendMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__stopByCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__tick (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.fini (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addUpgradePanelHandler (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.setUpgradeVisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addRespawnPanel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.setCurrentHandler (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addRespawnMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.updateHandlersDependencies (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.clearQueue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.onHandlerRealised (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.handlersList (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener.addNotificationManager (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.IntEnum - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.IntEnum._member_type_ (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.MessageType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.MessageType - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.MessageType._member_type_ (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **INHERITS** -> battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__upgradeHideTimeout (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__deleteMessageFromQueue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.updateQueues (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.onMessageHide (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.hasMessage (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.checkOtherHandlers (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.addMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.tryToProceed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.clearAll (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.send (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.addMessageToQueues (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__getValidMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler - **INHERITS** -> battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.tryToProceed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.setState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.isUpgradeVisible (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler.checkOtherHandlers (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler.tryToProceed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.Event - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.notification_manager.Event.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)