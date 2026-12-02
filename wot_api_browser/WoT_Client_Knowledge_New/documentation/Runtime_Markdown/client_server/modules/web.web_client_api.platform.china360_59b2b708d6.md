# web.web_client_api.platform.china360

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.platform.china360
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:42

## Objects

### web.web_client_api.platform.china360

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/platform/china360.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "China360PlatformWebApi", 
    "DISTRIBUTION_PLATFORM", 
    "IPlatformWebApi", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.china360.China360PlatformWebApi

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

### web.web_client_api.platform.china360.China360PlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.china360.China360PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.china360.China360PlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.china360.China360PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.china360.China360PlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.china360.China360PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.china360.DISTRIBUTION_PLATFORM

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

### web.web_client_api.platform.china360.DISTRIBUTION_PLATFORM._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.china360.DISTRIBUTION_PLATFORM"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.china360.IPlatformWebApi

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

### web.web_client_api.platform.china360.IPlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.china360.IPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.china360.IPlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.china360.IPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.platform.china360.IPlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.platform.china360.IPlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- web.web_client_api.platform.china360.China360PlatformWebApi - **INHERITS** -> web.web_client_api.platform.base.IPlatformWebApi (Runtime class __bases__)
- web.web_client_api.platform.china360.China360PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.china360.China360PlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.china360.China360PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.china360.China360PlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.china360.China360PlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.china360.China360PlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.china360.IPlatformWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.platform.china360.IPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.china360.IPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.china360.IPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.china360.IPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.china360.IPlatformWebApi - **DECLARES_METHOD** -> web.web_client_api.platform.china360.IPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.china360.DISTRIBUTION_PLATFORM - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.platform.china360.DISTRIBUTION_PLATFORM - **DECLARES_METHOD** -> web.web_client_api.platform.china360.DISTRIBUTION_PLATFORM._member_type_ (Runtime class dictionary)