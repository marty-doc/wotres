# web.web_client_api.shop.boosters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/web.web_client_api.shop.boosters
- **Objects:** 62
- **Updated:** 2026-12-02 11:23:44

## Objects

### web.web_client_api.shop.boosters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/boosters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BoostersInfoWebApiMixin", 
    "Field", 
    "IGoodiesCache", 
    "REQ_CRITERIA", 
    "W2CSchema", 
    "_ActiveBoostersSchema", 
    "absolute_import", 
    "dependency", 
    "w2c"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.BoostersInfoWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BoostersInfoWebApiMixin__goodiesCache", 
    "getActiveBoosters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.BoostersInfoWebApiMixin.getActiveBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.BoostersInfoWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.Field"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication

### web.web_client_api.shop.boosters.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Hangar and Garage, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

### web.web_client_api.shop.boosters.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

### web.web_client_api.shop.boosters.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.boosters.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.boosters.REQ_CRITERIA"
}

**Additional Topics:** Client-Server Communication, Store and Purchases, Vehicles

### web.web_client_api.shop.boosters.W2CSchema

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

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters._ActiveBoostersSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "filter_types"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### web.web_client_api.shop.boosters.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Store and Purchases

## Relationships

- web.web_client_api.shop.boosters._ActiveBoostersSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.boosters.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.boosters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.boosters.BoostersInfoWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.boosters.BoostersInfoWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.BoostersInfoWebApiMixin.getActiveBoosters (Runtime class dictionary)
- web.web_client_api.shop.boosters.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.boosters.Field - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.boosters.Field - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.NONE (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.SHELL (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.SECRET (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.BADGE (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.ALL (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- web.web_client_api.shop.boosters.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.fini (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getDemountKits (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.clear (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getDiscount (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getDiscounts (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getDemountKit (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.init (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getGoodie (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- web.web_client_api.shop.boosters.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.boosters.IGoodiesCache.getMentoringLicense (Runtime class dictionary)