# one_time_gift.notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.notification
- **Objects:** 15
- **Updated:** 2026-12-02 11:22:16

## Objects

### one_time_gift.notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/notification/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "RewardAvailableListener", 
    "absolute_import", 
    "decorators", 
    "listeners", 
    "registerNotificationsListeners", 
    "registerOTGNotificationsListeners"
  ]
}

**Additional Topics:** Social Features and Communication

### one_time_gift.notification.RewardAvailableListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_RewardAvailableListener__ENTITY_ID", 
    "_RewardAvailableListener__hasNotification", 
    "_RewardAvailableListener__isLoginPopup", 
    "_RewardAvailableListener__isLoginPopupBlocked", 
    "_RewardAvailableListener__isPopUpNotification", 
    "_RewardAvailableListener__isSeniorityAwardsStageCompleted", 
    "_RewardAvailableListener__itemsCache", 
    "_RewardAvailableListener__notifyAsPopup", 
    "_RewardAvailableListener__oneTimeGiftController", 
    "_RewardAvailableListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__hasNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isPopUpNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__notifyAsPopup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.RewardAvailableListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.registerNotificationsListeners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (listenerClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.registerOTGNotificationsListeners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- one_time_gift.notification - **IMPORTS** -> one_time_gift.notification.listeners (Runtime module namespace reference)
- one_time_gift.notification.RewardAvailableListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__notifyAsPopup (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener._createDecorator (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener.stop (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isPopUpNotification (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__hasNotification (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener.start (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopup (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener._createNotificationData (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__tryNotify (Runtime class dictionary)
- one_time_gift.notification - **IMPORTS** -> one_time_gift.notification.decorators (Runtime module namespace reference)