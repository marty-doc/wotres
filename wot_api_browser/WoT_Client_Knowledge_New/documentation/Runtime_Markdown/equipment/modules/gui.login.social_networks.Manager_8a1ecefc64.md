# gui.login.social_networks.Manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.login.social_networks.Manager
- **Objects:** 46
- **Updated:** 2026-12-02 11:14:29

## Objects

### gui.login.social_networks.Manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/login/social_networks/Manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "CONNECTION_METHOD", 
    "CredentialsLoginManager", 
    "GUI_SETTINGS", 
    "Manager", 
    "SOCIAL_NETWORKS", 
    "WebBridge"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CONNECTION_METHOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BASIC", 
    "TOKEN", 
    "TOKEN2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_Manager__dumpUserName", 
    "_Manager__onServerSettingsChanged", 
    "_getHost", 
    "_onLoggedOn", 
    "_onRejected", 
    "_onWGCInitiated", 
    "_showSecurityMessage", 
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "connectionMgr", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "lobbyContext", 
    "removeOnWgcErrorListener", 
    "servers", 
    "settingsCore", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "skeletons.gui.login_manager.ILoginManager"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager._Manager__dumpUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager._Manager__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Resources and Configuration

### gui.login.social_networks.Manager.CredentialsLoginManager._getHost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, authMethod, hostName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager._onLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager._onRejected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager._onWGCInitiated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager._showSecurityMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Security and Validation, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** Events and Handlers, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** Events and Handlers, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.CredentialsLoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.CredentialsLoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.GUI_SETTINGS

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

**Additional Topics:** User Interface, Networking and Protocols, Resources and Configuration, Social Features and Communication

### gui.login.social_networks.Manager.Manager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fini", 
    "getAvailableSocialNetworks", 
    "init", 
    "initiateSocialLogin"
  ], 
  "bases": [
    "gui.login.Manager.Manager"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.Manager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.Manager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.Manager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.Manager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.Manager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.Manager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.Manager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.Manager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.SOCIAL_NETWORKS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FACEBOOK", 
    "GOOGLE", 
    "NAVER", 
    "ODNOKLASSNIKI", 
    "TWITTER", 
    "VKONTAKTE", 
    "WGNI", 
    "YAHOO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.WebBridge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_WebBridge__finiDataServer", 
    "_WebBridge__getWgniBaseURL", 
    "_WebBridge__getWgniParams", 
    "_WebBridge__initDataServer", 
    "_WebBridge__onDataServerReceivedData", 
    "connectionMgr", 
    "fini", 
    "initiateLogin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.WebBridge._WebBridge__finiDataServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.WebBridge"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.WebBridge._WebBridge__getWgniBaseURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isRegistration=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.WebBridge"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.WebBridge._WebBridge__getWgniParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isExternal, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.WebBridge"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.WebBridge._WebBridge__initDataServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enableEncryption)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.WebBridge"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.WebBridge._WebBridge__onDataServerReceivedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, spaID, socialNetwork)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.WebBridge"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.WebBridge.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.WebBridge"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.WebBridge.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginParams, isExternal, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager.WebBridge"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

## Relationships

- gui.login.social_networks.Manager.CredentialsLoginManager - **INHERITS** -> skeletons.gui.login_manager.ILoginManager (Runtime class __bases__)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager._Manager__onServerSettingsChanged (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_PROPERTY** -> gui.login.social_networks.Manager.CredentialsLoginManager.servers (Runtime property descriptor)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.fini (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager._onWGCInitiated (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.initiateLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager._showSecurityMessage (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.init (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager._getHost (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager._onLoggedOn (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.writePreferences (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.getWgcPublication (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager._onRejected (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager._Manager__dumpUserName (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.tryWgcLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.clearToken2Preference (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_PROPERTY** -> gui.login.social_networks.Manager.CredentialsLoginManager.wgcAvailable (Runtime property descriptor)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.initiateRelogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.clearPreferences (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.getPreference (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.CredentialsLoginManager.stopWgc (Runtime class dictionary)
- gui.login.social_networks.Manager.CredentialsLoginManager - **DECLARES_PROPERTY** -> gui.login.social_networks.Manager.CredentialsLoginManager.isWgcSteam (Runtime property descriptor)
- gui.login.social_networks.Manager.SOCIAL_NETWORKS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.Manager.CONNECTION_METHOD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.Manager.Manager - **INHERITS** -> gui.login.Manager.Manager (Runtime class __bases__)
- gui.login.social_networks.Manager.Manager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.Manager.fini (Runtime class dictionary)
- gui.login.social_networks.Manager.Manager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.Manager.initiateSocialLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.Manager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.Manager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.social_networks.Manager.Manager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.Manager.init (Runtime class dictionary)
- gui.login.social_networks.Manager - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.social_networks.Manager.WebBridge - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.Manager.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.Manager.WebBridge._WebBridge__onDataServerReceivedData (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.Manager.WebBridge._WebBridge__finiDataServer (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.Manager.WebBridge.fini (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.Manager.WebBridge._WebBridge__initDataServer (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.Manager.WebBridge.initiateLogin (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.Manager.WebBridge._WebBridge__getWgniBaseURL (Runtime class dictionary)
- gui.login.social_networks.Manager.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.Manager.WebBridge._WebBridge__getWgniParams (Runtime class dictionary)
- gui.login.social_networks.Manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)