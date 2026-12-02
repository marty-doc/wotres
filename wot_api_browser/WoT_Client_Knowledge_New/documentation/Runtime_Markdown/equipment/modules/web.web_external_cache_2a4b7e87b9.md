# web.web_external_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/web.web_external_cache
- **Objects:** 3
- **Updated:** 2026-12-02 11:23:49

## Objects

### web.web_external_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_external_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IWebExternalCache"
  ]
}

### web.web_external_cache.IWebExternalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "IStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_external_cache.IWebExternalCache.IStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_external_cache.IWebExternalCache"
}

## Relationships

- web.web_external_cache.IWebExternalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_external_cache.IWebExternalCache - **DECLARES_METHOD** -> web.web_external_cache.IWebExternalCache.IStorage (Runtime class dictionary)