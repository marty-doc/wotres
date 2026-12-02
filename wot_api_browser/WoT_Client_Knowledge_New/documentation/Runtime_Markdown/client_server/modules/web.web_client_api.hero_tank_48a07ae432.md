# web.web_client_api.hero_tank

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.hero_tank
- **Objects:** 7
- **Updated:** 2026-12-02 11:23:41

## Objects

### web.web_client_api.hero_tank

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/hero_tank/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HeroTankWebApi", 
    "HeroTankWebApiMixin", 
    "absolute_import", 
    "vehicle", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.hero_tank.HeroTankWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.hero_tank.vehicle.HeroTankWebApiMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.hero_tank.HeroTankWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.hero_tank.HeroTankWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### web.web_client_api.hero_tank.HeroTankWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HeroTankWebApiMixin__heroControl", 
    "getName", 
    "showPreview"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.hero_tank.HeroTankWebApiMixin.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.hero_tank.HeroTankWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.hero_tank.HeroTankWebApiMixin.showPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.hero_tank.HeroTankWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.hero_tank.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- web.web_client_api.hero_tank.HeroTankWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.hero_tank.HeroTankWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.hero_tank.HeroTankWebApiMixin.getName (Runtime class dictionary)
- web.web_client_api.hero_tank.HeroTankWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.hero_tank.HeroTankWebApiMixin.showPreview (Runtime class dictionary)
- web.web_client_api.hero_tank.HeroTankWebApi - **INHERITS** -> web.web_client_api.hero_tank.vehicle.HeroTankWebApiMixin (Runtime class __bases__)
- web.web_client_api.hero_tank.HeroTankWebApi - **DECLARES_METHOD** -> web.web_client_api.hero_tank.HeroTankWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.hero_tank - **IMPORTS** -> web.web_client_api.hero_tank.vehicle (Runtime module namespace reference)