# web

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/web
- **Objects:** 1
- **Updated:** 2026-12-02 11:23:38

## Objects

### web

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "cache", 
    "client_web_api", 
    "common", 
    "web_client_api", 
    "web_external_cache"
  ]
}

## Relationships

- web - **IMPORTS** -> web.common (Runtime module namespace reference)
- web - **IMPORTS** -> web.cache (Runtime module namespace reference)
- web - **IMPORTS** -> web.web_external_cache (Runtime module namespace reference)
- web - **IMPORTS** -> web.web_client_api (Runtime module namespace reference)
- web - **IMPORTS** -> web.client_web_api (Runtime module namespace reference)