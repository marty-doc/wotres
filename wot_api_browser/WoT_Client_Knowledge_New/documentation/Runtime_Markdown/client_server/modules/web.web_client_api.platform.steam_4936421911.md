# web.web_client_api.platform.steam

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.platform.steam
- **Objects:** 13
- **Updated:** 2026-12-02 11:23:42

## Objects

### web.web_client_api.platform.steam

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/platform/steam.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DISTRIBUTION_PLATFORM", 
    "IPlatformWebApi", 
    "Steam", 
    "SteamPlatformWebApi", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.DISTRIBUTION_PLATFORM

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CHINA_360", 
    "EPIC", 
    "STEAM", 
    "WG", 
    "WIN_STORE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.DISTRIBUTION_PLATFORM._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.steam.DISTRIBUTION_PLATFORM"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.IPlatformWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getType", 
    "isConnected", 
    "isInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.IPlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.steam.IPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.IPlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.steam.IPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.IPlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.steam.IPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.SteamPlatformWebApi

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

### web.web_client_api.platform.steam.SteamPlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.steam.SteamPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.SteamPlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.steam.SteamPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.SteamPlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.steam.SteamPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam.SteamPlatformWebApi.isOverlayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.steam.SteamPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.steam._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

## Relationships

- web.web_client_api.platform.steam.SteamPlatformWebApi - **INHERITS** -> web.web_client_api.platform.base.IPlatformWebApi (Runtime class __bases__)
- web.web_client_api.platform.steam.SteamPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.steam.SteamPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.steam.SteamPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.steam.SteamPlatformWebApi.isOverlayEnabled (Runtime class dictionary)
- web.web_client_api.platform.steam.SteamPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.steam.SteamPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.steam.SteamPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.steam.SteamPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.steam - **IMPORTS** -> logging (Runtime module namespace reference)
- web.web_client_api.platform.steam - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.platform.steam.IPlatformWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.platform.steam.IPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.steam.IPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.steam.IPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.steam.IPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.steam.IPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.steam.IPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.steam.DISTRIBUTION_PLATFORM - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.platform.steam.DISTRIBUTION_PLATFORM - **DECLARES_METHOD** -> web.web_client_api.platform.steam.DISTRIBUTION_PLATFORM._member_type_ (Runtime class dictionary)
- web.web_client_api.platform.steam - **IMPORTS** -> Steam (Runtime module namespace reference)