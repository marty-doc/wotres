# gui.impl.lobby.gf_notifications.cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.gf_notifications.cache
- **Objects:** 8
- **Updated:** 2026-12-02 11:12:03

## Objects

### gui.impl.lobby.gf_notifications.cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/gf_notifications/cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "GFNotificationsCache", 
    "IGFNotificationsCache", 
    "getCache", 
    "singleton", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.cache.GFNotificationsCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GFNotificationsCache__data", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.impl.lobby.gf_notifications.cache.GFNotificationsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_IGFNotificationsCache__data", 
    "clear", 
    "getPayload", 
    "setPayload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.setPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, payload)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.cache.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.cache.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.setPayload (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.getPayload (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.cache.IGFNotificationsCache.clear (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.cache - **EXPOSES_RUNTIME_INSTANCE** -> gui.impl.lobby.gf_notifications.cache.GFNotificationsCache (Instance found in module global namespace)
- gui.impl.lobby.gf_notifications.cache - **IMPORTS** -> typing (Runtime module namespace reference)