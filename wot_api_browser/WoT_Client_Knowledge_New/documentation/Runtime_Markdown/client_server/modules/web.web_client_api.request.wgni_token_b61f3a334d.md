# web.web_client_api.request.wgni_token

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.request.wgni_token
- **Objects:** 7
- **Updated:** 2026-12-02 11:23:43

## Objects

### web.web_client_api.request.wgni_token

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/request/wgni_token.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "TOKEN_TYPE", 
    "W2CSchema", 
    "WgniTokenWebApiMixin", 
    "absolute_import", 
    "getTokenRequester", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### web.web_client_api.request.wgni_token.TOKEN_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COOLDOWNS", 
    "SERVICE_NAMES", 
    "WGNI", 
    "WGNI_JWT", 
    "WOTB", 
    "WOTG", 
    "XMPPCS"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### web.web_client_api.request.wgni_token.W2CSchema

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### web.web_client_api.request.wgni_token.WgniTokenWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "wgniToken"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### web.web_client_api.request.wgni_token.WgniTokenWebApiMixin.wgniToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### web.web_client_api.request.wgni_token.getTokenRequester

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### web.web_client_api.request.wgni_token.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- web.web_client_api.request.wgni_token.WgniTokenWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.wgni_token.WgniTokenWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.request.wgni_token.WgniTokenWebApiMixin.wgniToken (Runtime class dictionary)
- web.web_client_api.request.wgni_token.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)