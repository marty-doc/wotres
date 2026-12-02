# gui.login

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.login
- **Objects:** 25
- **Updated:** 2026-12-02 11:14:27

## Objects

### gui.login

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/login/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "ILoginManager", 
    "Manager", 
    "Preferences", 
    "Servers", 
    "getLoginManagerConfig", 
    "social_networks"
  ]
}

**Additional Topics:** User Interface

### gui.login.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.login.ILoginManager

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

**Additional Topics:** User Interface

### gui.login.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.login.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.login.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.login.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.login.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.ILoginManager"
}

**Additional Topics:** User Interface

### gui.login.getLoginManagerConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- gui.login.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.writePreferences (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_PROPERTY** -> gui.login.ILoginManager.servers (Runtime property descriptor)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.fini (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_PROPERTY** -> gui.login.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_PROPERTY** -> gui.login.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.init (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.stopWgc (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.getPreference (Runtime class dictionary)
- gui.login.ILoginManager - **DECLARES_METHOD** -> gui.login.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.login - **IMPORTS** -> gui.login.Preferences (Runtime module namespace reference)
- gui.login - **IMPORTS** -> gui.login.social_networks (Runtime module namespace reference)
- gui.login - **IMPORTS** -> gui.login.Servers (Runtime module namespace reference)
- gui.login - **IMPORTS** -> gui.login.Manager (Runtime module namespace reference)
- gui.login - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)