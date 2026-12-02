# gui.clans.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.interfaces
- **Objects:** 16
- **Updated:** 2026-12-02 11:04:50

## Objects

### gui.clans.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IClanListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.interfaces.IClanListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "onAccountAppsReceived", 
    "onAccountClanInfoReceived", 
    "onAccountClanProfileChanged", 
    "onAccountInvitesReceived", 
    "onAccountWebVitalInfoChanged", 
    "onClanAppStateChanged", 
    "onClanAppsCountReceived", 
    "onClanEnableChanged", 
    "onClanInfoReceived", 
    "onClanInvitesCountReceived", 
    "onClanInvitesStateChanged", 
    "onClanWebVitalInfoChanged", 
    "onMembersListChanged", 
    "onWgncNotificationReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onAccountAppsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onAccountClanInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onAccountClanProfileChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onAccountInvitesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.clans.interfaces.IClanListener.onAccountWebVitalInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onClanAppStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onClanAppsCountReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, appsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onClanEnableChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onClanInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onClanInvitesCountReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, invitesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.clans.interfaces.IClanListener.onClanInvitesStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteIds, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.clans.interfaces.IClanListener.onClanWebVitalInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, fieldName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.interfaces.IClanListener.onWgncNotificationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

## Relationships

- gui.clans.interfaces.IClanListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onClanWebVitalInfoChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onClanInvitesStateChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onAccountClanInfoReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onClanEnableChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onAccountAppsReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onClanAppsCountReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onClanInvitesCountReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onWgncNotificationReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onAccountWebVitalInfoChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onAccountClanProfileChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onClanInfoReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onMembersListChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onClanAppStateChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener - **DECLARES_METHOD** -> gui.clans.interfaces.IClanListener.onAccountInvitesReceived (Runtime class dictionary)