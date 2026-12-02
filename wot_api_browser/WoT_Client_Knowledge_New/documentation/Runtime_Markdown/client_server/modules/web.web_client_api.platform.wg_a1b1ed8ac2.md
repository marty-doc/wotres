# web.web_client_api.platform.wg

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.platform.wg
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:42

## Objects

### web.web_client_api.platform.wg

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/platform/wg.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DISTRIBUTION_PLATFORM", 
    "IPlatformWebApi", 
    "WgPlatformWebApi", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.wg.DISTRIBUTION_PLATFORM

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

### web.web_client_api.platform.wg.DISTRIBUTION_PLATFORM._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.wg.DISTRIBUTION_PLATFORM"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.wg.IPlatformWebApi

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

### web.web_client_api.platform.wg.IPlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.wg.IPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.wg.IPlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.wg.IPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.wg.IPlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.wg.IPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.wg.WgPlatformWebApi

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

### web.web_client_api.platform.wg.WgPlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.wg.WgPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.wg.WgPlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.wg.WgPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.wg.WgPlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.wg.WgPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- web.web_client_api.platform.wg.IPlatformWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.platform.wg.IPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.wg.IPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.wg.IPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.wg.IPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.wg.IPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.wg.IPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.wg.WgPlatformWebApi - **INHERITS** -> web.web_client_api.platform.base.IPlatformWebApi (Runtime class __bases__)
- web.web_client_api.platform.wg.WgPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.wg.WgPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.wg.WgPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.wg.WgPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.wg.WgPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.wg.WgPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.wg.DISTRIBUTION_PLATFORM - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.platform.wg.DISTRIBUTION_PLATFORM - **DECLARES_METHOD** -> web.web_client_api.platform.wg.DISTRIBUTION_PLATFORM._member_type_ (Runtime class dictionary)