# resource_well.notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.notification
- **Objects:** 25
- **Updated:** 2026-12-02 11:22:39

## Objects

### resource_well.notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/notification/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "OpenResourceWellProgressionStartWindow", 
    "OpenResourceWellProgressionWindow", 
    "ResourceWellListener", 
    "absolute_import", 
    "actions_handlers", 
    "decorators", 
    "listeners", 
    "registerNotificationsActionsHandlers", 
    "registerNotificationsListeners", 
    "registerResourceWellNotifications"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.notification.OpenResourceWellProgressionStartWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.notification.OpenResourceWellProgressionStartWindow.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionStartWindow"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.notification.OpenResourceWellProgressionStartWindow.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionStartWindow"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.notification.OpenResourceWellProgressionStartWindow.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionStartWindow"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.notification.OpenResourceWellProgressionWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.notification.OpenResourceWellProgressionWindow.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionWindow"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.notification.OpenResourceWellProgressionWindow.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionWindow"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.notification.OpenResourceWellProgressionWindow.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionWindow"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ResourceWellListener__RESOURCE_WELL_MESSAGES", 
    "_ResourceWellListener__START_ENTITY_ID", 
    "_ResourceWellListener__checkPause", 
    "_ResourceWellListener__getSingleVehicleText", 
    "_ResourceWellListener__getTwoVehiclesText", 
    "_ResourceWellListener__onEventStateUpdated", 
    "_ResourceWellListener__pushEnabled", 
    "_ResourceWellListener__pushFinished", 
    "_ResourceWellListener__pushPaused", 
    "_ResourceWellListener__pushStarted", 
    "_ResourceWellListener__resourceWell", 
    "_ResourceWellListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__RESOURCE_WELL_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** XML and Game Configuration, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__checkPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__getSingleVehicleText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Localization and Text, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__getTwoVehiclesText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Localization and Text, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__onEventStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__pushEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__pushFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__pushPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__pushStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener._ResourceWellListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.ResourceWellListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.registerNotificationsActionsHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handlersClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.registerNotificationsListeners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (listenerClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.registerResourceWellNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

## Relationships

- resource_well.notification.OpenResourceWellProgressionWindow - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- resource_well.notification.OpenResourceWellProgressionWindow - **DECLARES_METHOD** -> resource_well.notification.OpenResourceWellProgressionWindow.doAction (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionWindow - **DECLARES_METHOD** -> resource_well.notification.OpenResourceWellProgressionWindow.getActions (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionWindow - **DECLARES_METHOD** -> resource_well.notification.OpenResourceWellProgressionWindow.getNotType (Runtime class dictionary)
- resource_well.notification - **IMPORTS** -> resource_well.notification.listeners (Runtime module namespace reference)
- resource_well.notification - **IMPORTS** -> resource_well.notification.actions_handlers (Runtime module namespace reference)
- resource_well.notification.OpenResourceWellProgressionStartWindow - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- resource_well.notification.OpenResourceWellProgressionStartWindow - **DECLARES_METHOD** -> resource_well.notification.OpenResourceWellProgressionStartWindow.doAction (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionStartWindow - **DECLARES_METHOD** -> resource_well.notification.OpenResourceWellProgressionStartWindow.getActions (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionStartWindow - **DECLARES_METHOD** -> resource_well.notification.OpenResourceWellProgressionStartWindow.getNotType (Runtime class dictionary)
- resource_well.notification - **IMPORTS** -> resource_well.notification.decorators (Runtime module namespace reference)
- resource_well.notification.ResourceWellListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__onEventStateUpdated (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener.stop (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__pushPaused (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__checkPause (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__pushEnabled (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__pushFinished (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__getTwoVehiclesText (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__getSingleVehicleText (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__RESOURCE_WELL_MESSAGES (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__tryNotify (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener.start (Runtime class dictionary)
- resource_well.notification.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.ResourceWellListener._ResourceWellListener__pushStarted (Runtime class dictionary)