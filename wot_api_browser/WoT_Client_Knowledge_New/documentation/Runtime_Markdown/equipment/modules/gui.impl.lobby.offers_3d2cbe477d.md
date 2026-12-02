# gui.impl.lobby.offers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.offers
- **Objects:** 4
- **Updated:** 2026-12-02 11:12:44

## Objects

### gui.impl.lobby.offers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/offers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GF_RES_PROTOCOL", 
    "getAbsoluteUrl", 
    "getGfImagePath", 
    "offer_banner_window", 
    "offer_gift_dialog", 
    "offer_gifts_window", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.offers.GF_RES_PROTOCOL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.impl.lobby.offers.getAbsoluteUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.offers.getGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface, Store and Purchases

## Relationships

- gui.impl.lobby.offers - **IMPORTS** -> gui.impl.lobby.offers.offer_banner_window (Runtime module namespace reference)
- gui.impl.lobby.offers - **IMPORTS** -> gui.impl.lobby.offers.offer_gift_dialog (Runtime module namespace reference)
- gui.impl.lobby.offers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.offers.GF_RES_PROTOCOL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers - **IMPORTS** -> gui.impl.lobby.offers.offer_gifts_window (Runtime module namespace reference)