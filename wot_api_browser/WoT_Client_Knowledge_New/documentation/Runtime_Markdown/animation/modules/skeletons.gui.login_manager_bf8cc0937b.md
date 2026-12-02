# skeletons.gui.login_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.login_manager
- **Objects:** 23
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.login_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/login_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ILoginManager", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.login_manager.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### skeletons.gui.login_manager.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### skeletons.gui.login_manager.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.login_manager.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.login_manager.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.login_manager.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.login_manager.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.writePreferences (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.getWgcPublication (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_PROPERTY** -> skeletons.gui.login_manager.ILoginManager.servers (Runtime property descriptor)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.fini (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_PROPERTY** -> skeletons.gui.login_manager.ILoginManager.isWgcSteam (Runtime property descriptor)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.tryWgcLogin (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.clearToken2Preference (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_PROPERTY** -> skeletons.gui.login_manager.ILoginManager.wgcAvailable (Runtime property descriptor)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.clearPreferences (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.initiateRelogin (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.init (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.stopWgc (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.getPreference (Runtime class dictionary)
- skeletons.gui.login_manager.ILoginManager - **DECLARES_METHOD** -> skeletons.gui.login_manager.ILoginManager.initiateLogin (Runtime class dictionary)
- skeletons.gui.login_manager - **IMPORTS** -> typing (Runtime module namespace reference)