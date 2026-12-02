# gui.login.social_networks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.login.social_networks
- **Objects:** 7
- **Updated:** 2026-12-02 11:14:28

## Objects

### gui.login.social_networks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/login/social_networks/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DataServer", 
    "Manager", 
    "RequestHandler", 
    "SOCIAL_NETWORKS", 
    "WebBridge"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager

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

### gui.login.social_networks.Manager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.Manager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.Manager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.SOCIAL_NETWORKS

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

## Relationships

- gui.login.social_networks.SOCIAL_NETWORKS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.social_networks - **IMPORTS** -> gui.login.social_networks.DataServer (Runtime module namespace reference)
- gui.login.social_networks.Manager - **INHERITS** -> gui.login.Manager.Manager (Runtime class __bases__)
- gui.login.social_networks.Manager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.fini (Runtime class dictionary)
- gui.login.social_networks.Manager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.initiateSocialLogin (Runtime class dictionary)
- gui.login.social_networks.Manager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.login.social_networks.Manager - **DECLARES_METHOD** -> gui.login.social_networks.Manager.init (Runtime class dictionary)
- gui.login.social_networks - **IMPORTS** -> gui.login.social_networks.RequestHandler (Runtime module namespace reference)
- gui.login.social_networks - **IMPORTS** -> gui.login.social_networks.WebBridge (Runtime module namespace reference)