# grinch.notifications.action_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.notifications.action_handlers
- **Objects:** 25
- **Updated:** 2026-12-02 11:00:32

## Objects

### grinch.notifications.action_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/notifications/action_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "GrinchSwitchPrbActionHandler", 
    "IGrinchController", 
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "_switchGrinch", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.NOTIFICATION_TYPE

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

### grinch.notifications.action_handlers.NavigationDisabledActionHandler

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

### grinch.notifications.action_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.NavigationDisabledActionHandler._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.NavigationDisabledActionHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.NavigationDisabledActionHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.notifications.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers.NavigationDisabledActionHandler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.notifications.action_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### grinch.notifications.action_handlers._switchGrinch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- grinch.notifications.action_handlers.NavigationDisabledActionHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- grinch.notifications.action_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> grinch.notifications.action_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- grinch.notifications.action_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> grinch.notifications.action_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- grinch.notifications.action_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> grinch.notifications.action_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- grinch.notifications.action_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> grinch.notifications.action_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- grinch.notifications.action_handlers.NavigationDisabledActionHandler - **DECLARES_PROPERTY** -> grinch.notifications.action_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- grinch.notifications.action_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.notifications.action_handlers.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.selectMode (Runtime class dictionary)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.getConfig (Runtime class dictionary)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_PROPERTY** -> grinch.notifications.action_handlers.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.notifications.action_handlers.IGrinchController - **DECLARES_METHOD** -> grinch.notifications.action_handlers.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.notifications.action_handlers.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler - **DECLARES_METHOD** -> grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler.doAction (Runtime class dictionary)
- grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler - **DECLARES_METHOD** -> grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler.getActions (Runtime class dictionary)
- grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler - **DECLARES_METHOD** -> grinch.notifications.action_handlers.GrinchSwitchPrbActionHandler.getNotType (Runtime class dictionary)