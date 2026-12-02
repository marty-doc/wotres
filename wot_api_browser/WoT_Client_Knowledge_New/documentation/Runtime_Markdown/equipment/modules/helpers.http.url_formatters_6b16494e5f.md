# helpers.http.url_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.http.url_formatters
- **Objects:** 4
- **Updated:** 2026-12-02 11:18:16

## Objects

### helpers.http.url_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/http/url_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "URL_PARTS_IDS", 
    "absolute_import", 
    "addParamsToUrlQuery", 
    "parse", 
    "separateQuery", 
    "typing"
  ]
}

### helpers.http.url_formatters.URL_PARTS_IDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "FRAGMENT", 
    "NETLOC", 
    "PARAMS", 
    "PATH", 
    "QUERY", 
    "SCHEME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.http.url_formatters.addParamsToUrlQuery

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.http.url_formatters.separateQuery

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.http.url_formatters - **IMPORTS** -> future.moves.urllib.parse (Runtime module namespace reference)
- helpers.http.url_formatters.URL_PARTS_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.http.url_formatters - **IMPORTS** -> typing (Runtime module namespace reference)