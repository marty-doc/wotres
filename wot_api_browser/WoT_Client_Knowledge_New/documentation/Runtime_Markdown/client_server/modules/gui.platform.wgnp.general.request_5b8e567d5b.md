# gui.platform.wgnp.general.request

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.platform.wgnp.general.request
- **Objects:** 9
- **Updated:** 2026-12-02 11:15:02

## Objects

### gui.platform.wgnp.general.request

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/wgnp/general/request.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AccountCountryParams", 
    "Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.general.request.AccountCountryParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "method", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.general.request.Params

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_addHost", 
    "_prepareHeaders", 
    "_prepareUrl", 
    "addUserAgentHeader", 
    "auth", 
    "encodePostData", 
    "getHash", 
    "headers", 
    "method", 
    "postData", 
    "proofOfWorkURL", 
    "queryParams", 
    "response", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.general.request.Params._addHost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.general.request.Params._prepareHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.general.request.Params._prepareUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.general.request.Params.encodePostData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.general.request.Params.getHash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.wgnp.general.request.Params.response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.request.Params"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.platform.wgnp.general.request.Params - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.general.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.general.request.Params._addHost (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.general.request.Params.encodePostData (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.general.request.Params.response (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.general.request.Params._prepareUrl (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.general.request.Params._prepareHeaders (Runtime class dictionary)
- gui.platform.wgnp.general.request.Params - **DECLARES_METHOD** -> gui.platform.wgnp.general.request.Params.getHash (Runtime class dictionary)
- gui.platform.wgnp.general.request.AccountCountryParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)