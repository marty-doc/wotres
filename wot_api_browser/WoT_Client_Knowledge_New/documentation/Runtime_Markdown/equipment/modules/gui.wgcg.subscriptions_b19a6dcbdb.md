# gui.wgcg.subscriptions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg.subscriptions
- **Objects:** 31
- **Updated:** 2026-12-02 11:17:59

## Objects

### gui.wgcg.subscriptions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/subscriptions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IClanListener", 
    "ListenersCollection", 
    "WebListeners"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.subscriptions.IClanListener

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

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onAccountAppsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onAccountClanInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onAccountClanProfileChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onAccountInvitesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface, Social Features and Communication

### gui.wgcg.subscriptions.IClanListener.onAccountWebVitalInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onClanAppStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onClanAppsCountReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, appsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onClanEnableChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onClanInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onClanInvitesCountReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, invitesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface, Social Features and Communication

### gui.wgcg.subscriptions.IClanListener.onClanInvitesStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteIds, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface, Social Features and Communication

### gui.wgcg.subscriptions.IClanListener.onClanWebVitalInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, fieldName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.wgcg.subscriptions.IClanListener.onWgncNotificationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface, Social Features and Communication

### gui.wgcg.subscriptions.ListenersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_invokeListeners", 
    "_setListenerClass", 
    "addListener", 
    "addMutualListeners", 
    "clear", 
    "getListenersIterator", 
    "hasListener", 
    "removeListener", 
    "resume", 
    "suspend"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection._invokeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection._setListenerClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listenerClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection.addMutualListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mutualListeners)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection.getListenersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection.hasListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.ListenersCollection.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.WebListeners

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addListener", 
    "getListenersIterator", 
    "notify"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.WebListeners.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.WebListeners"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.WebListeners.getListenersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.WebListeners"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgcg.subscriptions.WebListeners.notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.subscriptions.WebListeners"
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.wgcg.subscriptions.ListenersCollection - **INHERITS** -> gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection.addListener (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection.suspend (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection.resume (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection.clear (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection.hasListener (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection - **DECLARES_METHOD** -> gui.wgcg.subscriptions.ListenersCollection.removeListener (Runtime class dictionary)
- gui.wgcg.subscriptions.WebListeners - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.wgcg.subscriptions.WebListeners - **DECLARES_METHOD** -> gui.wgcg.subscriptions.WebListeners.addListener (Runtime class dictionary)
- gui.wgcg.subscriptions.WebListeners - **DECLARES_METHOD** -> gui.wgcg.subscriptions.WebListeners.notify (Runtime class dictionary)
- gui.wgcg.subscriptions.WebListeners - **DECLARES_METHOD** -> gui.wgcg.subscriptions.WebListeners.getListenersIterator (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onClanWebVitalInfoChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onClanInvitesStateChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onAccountClanInfoReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onClanEnableChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onAccountAppsReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onClanAppsCountReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onClanInvitesCountReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onWgncNotificationReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onAccountWebVitalInfoChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onAccountClanProfileChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onClanInfoReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onMembersListChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onClanAppStateChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener - **DECLARES_METHOD** -> gui.wgcg.subscriptions.IClanListener.onAccountInvitesReceived (Runtime class dictionary)