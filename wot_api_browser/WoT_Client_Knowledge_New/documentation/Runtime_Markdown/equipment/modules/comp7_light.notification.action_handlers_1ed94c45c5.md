# comp7_light.notification.action_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.notification.action_handlers
- **Objects:** 13
- **Updated:** 2026-12-02 10:58:48

## Objects

### comp7_light.notification.action_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/notification/action_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "ShowComp7LightProgressionActionHandler", 
    "absolute_import", 
    "showComp7LightProgressionView"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.notification.action_handlers.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.notification.action_handlers.NavigationDisabledActionHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.notification.action_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.notification.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.notification.action_handlers.NavigationDisabledActionHandler._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.notification.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.notification.action_handlers.NavigationDisabledActionHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.notification.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.notification.action_handlers.NavigationDisabledActionHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.notification.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.notification.action_handlers.NavigationDisabledActionHandler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.notification.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler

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

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### comp7_light.notification.action_handlers.showComp7LightProgressionView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

## Relationships

- comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler - **DECLARES_METHOD** -> comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler.doAction (Runtime class dictionary)
- comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler - **DECLARES_METHOD** -> comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler.getActions (Runtime class dictionary)
- comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler - **DECLARES_METHOD** -> comp7_light.notification.action_handlers.ShowComp7LightProgressionActionHandler.getNotType (Runtime class dictionary)
- comp7_light.notification.action_handlers.NavigationDisabledActionHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- comp7_light.notification.action_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> comp7_light.notification.action_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- comp7_light.notification.action_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> comp7_light.notification.action_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- comp7_light.notification.action_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> comp7_light.notification.action_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- comp7_light.notification.action_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> comp7_light.notification.action_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- comp7_light.notification.action_handlers.NavigationDisabledActionHandler - **DECLARES_PROPERTY** -> comp7_light.notification.action_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- comp7_light.notification.action_handlers.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)