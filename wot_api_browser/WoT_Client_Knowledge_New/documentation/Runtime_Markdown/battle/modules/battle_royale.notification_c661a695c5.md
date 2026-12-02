# battle_royale.notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.notification
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:48

## Objects

### battle_royale.notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/notification/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ShowBRProgressionActionHandler", 
    "absolute_import", 
    "actions_handlers", 
    "decorators", 
    "registerClientNotificationHandlers", 
    "registerNotificationsActionsHandlers"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battle_royale.notification.ShowBRProgressionActionHandler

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### battle_royale.notification.ShowBRProgressionActionHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.notification.ShowBRProgressionActionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### battle_royale.notification.ShowBRProgressionActionHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.notification.ShowBRProgressionActionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### battle_royale.notification.ShowBRProgressionActionHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.notification.ShowBRProgressionActionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### battle_royale.notification.registerClientNotificationHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### battle_royale.notification.registerNotificationsActionsHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handlersClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

## Relationships

- battle_royale.notification.ShowBRProgressionActionHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- battle_royale.notification.ShowBRProgressionActionHandler - **DECLARES_METHOD** -> battle_royale.notification.ShowBRProgressionActionHandler.doAction (Runtime class dictionary)
- battle_royale.notification.ShowBRProgressionActionHandler - **DECLARES_METHOD** -> battle_royale.notification.ShowBRProgressionActionHandler.getActions (Runtime class dictionary)
- battle_royale.notification.ShowBRProgressionActionHandler - **DECLARES_METHOD** -> battle_royale.notification.ShowBRProgressionActionHandler.getNotType (Runtime class dictionary)
- battle_royale.notification - **IMPORTS** -> battle_royale.notification.actions_handlers (Runtime module namespace reference)
- battle_royale.notification - **IMPORTS** -> battle_royale.notification.decorators (Runtime module namespace reference)