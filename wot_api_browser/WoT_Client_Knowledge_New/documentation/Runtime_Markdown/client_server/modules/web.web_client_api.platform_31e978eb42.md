# web.web_client_api.platform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.platform
- **Objects:** 48
- **Updated:** 2026-12-02 11:23:42

## Objects

### web.web_client_api.platform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/platform/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "China360PlatformWebApi", 
    "ILoginManager", 
    "PlatformWebApi", 
    "SoftException", 
    "SteamPlatformWebApi", 
    "W2CSchema", 
    "WGC_PUBLICATION", 
    "WgPlatformWebApi", 
    "absolute_import", 
    "base", 
    "china360", 
    "dependency", 
    "steam", 
    "typing", 
    "w2c", 
    "w2capi", 
    "wg"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.China360PlatformWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getType", 
    "isConnected", 
    "isInited"
  ], 
  "bases": [
    "web.web_client_api.platform.base.IPlatformWebApi"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.China360PlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.China360PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.China360PlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.China360PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.China360PlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.China360PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.platform.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Platform and System Integration, Social Features and Communication

### web.web_client_api.platform.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### web.web_client_api.platform.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.platform.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.PlatformWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_PlatformWebApi__getApi", 
    "_PlatformWebApi__loginManager", 
    "_PlatformWebApi__mapping", 
    "getHandlers", 
    "getType", 
    "isConnected", 
    "isInited", 
    "isOverlayEnabled", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.PlatformWebApi._PlatformWebApi__getApi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.PlatformWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### web.web_client_api.platform.PlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.PlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.PlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.PlatformWebApi.isOverlayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### web.web_client_api.platform.SteamPlatformWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getType", 
    "isConnected", 
    "isInited", 
    "isOverlayEnabled"
  ], 
  "bases": [
    "web.web_client_api.platform.base.IPlatformWebApi"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.SteamPlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.SteamPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.SteamPlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.SteamPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.SteamPlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.SteamPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.SteamPlatformWebApi.isOverlayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.SteamPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.WGC_PUBLICATION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "NAMES", 
    "WGC_360", 
    "WGC_PC", 
    "WGC_STEAM", 
    "WGC_UNKNOWN"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.WgPlatformWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getType", 
    "isConnected", 
    "isInited"
  ], 
  "bases": [
    "web.web_client_api.platform.base.IPlatformWebApi"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.WgPlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.WgPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.WgPlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.WgPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.WgPlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.WgPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- web.web_client_api.platform.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.writePreferences (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.getWgcPublication (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_PROPERTY** -> web.web_client_api.platform.ILoginManager.servers (Runtime property descriptor)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.fini (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_PROPERTY** -> web.web_client_api.platform.ILoginManager.isWgcSteam (Runtime property descriptor)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.tryWgcLogin (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.clearToken2Preference (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_PROPERTY** -> web.web_client_api.platform.ILoginManager.wgcAvailable (Runtime property descriptor)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.clearPreferences (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.initiateRelogin (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.init (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.stopWgc (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.getPreference (Runtime class dictionary)
- web.web_client_api.platform.ILoginManager - **DECLARES_METHOD** -> web.web_client_api.platform.ILoginManager.initiateLogin (Runtime class dictionary)
- web.web_client_api.platform.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.platform.China360PlatformWebApi - **INHERITS** -> web.web_client_api.platform.base.IPlatformWebApi (Runtime class __bases__)
- web.web_client_api.platform.China360PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.China360PlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.China360PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.China360PlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.China360PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.China360PlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform - **IMPORTS** -> web.web_client_api.platform.wg (Runtime module namespace reference)
- web.web_client_api.platform.SteamPlatformWebApi - **INHERITS** -> web.web_client_api.platform.base.IPlatformWebApi (Runtime class __bases__)
- web.web_client_api.platform.SteamPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.SteamPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.SteamPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.SteamPlatformWebApi.isOverlayEnabled (Runtime class dictionary)
- web.web_client_api.platform.SteamPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.SteamPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.SteamPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.SteamPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.WgPlatformWebApi - **INHERITS** -> web.web_client_api.platform.base.IPlatformWebApi (Runtime class __bases__)
- web.web_client_api.platform.WgPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.WgPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.WgPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.WgPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.WgPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.WgPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform - **IMPORTS** -> web.web_client_api.platform.base (Runtime module namespace reference)
- web.web_client_api.platform - **IMPORTS** -> web.web_client_api.platform.steam (Runtime module namespace reference)
- web.web_client_api.platform - **IMPORTS** -> typing (Runtime module namespace reference)
- web.web_client_api.platform - **IMPORTS** -> web.web_client_api.platform.china360 (Runtime module namespace reference)
- web.web_client_api.platform - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.platform.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- web.web_client_api.platform.PlatformWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.platform.PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.PlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.PlatformWebApi._PlatformWebApi__getApi (Runtime class dictionary)
- web.web_client_api.platform.PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.PlatformWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.platform.PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.PlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.PlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.PlatformWebApi.isOverlayEnabled (Runtime class dictionary)