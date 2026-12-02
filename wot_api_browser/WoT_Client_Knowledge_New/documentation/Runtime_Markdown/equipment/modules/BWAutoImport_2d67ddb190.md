# BWAutoImport

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/BWAutoImport
- **Objects:** 9
- **Updated:** 2026-12-02 10:56:43

## Objects

### BWAutoImport

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/BWAutoImport.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "WeakMethodProxy", 
    "_fix_base_handler_in_urllib2", 
    "_fix_http_response_in_urllib2", 
    "_fix_namedtuple", 
    "_fix_ordered_dict", 
    "_fix_proxy_handler_in_urllib2", 
    "_fixed_asdict", 
    "_proxy", 
    "absolute_import", 
    "collections", 
    "inspect"
  ]
}

### BWAutoImport.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### BWAutoImport._fix_base_handler_in_urllib2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### BWAutoImport._fix_http_response_in_urllib2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### BWAutoImport._fix_namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWAutoImport._fix_ordered_dict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWAutoImport._fix_proxy_handler_in_urllib2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### BWAutoImport._fixed_asdict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BWAutoImport._proxy

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

proxy(object[, callback]) -- create a proxy object that weakly
references 'object'.  'callback', if given, is called with a
reference to the proxy when 'object' is about to be finalized.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

## Relationships

- BWAutoImport - **IMPORTS** -> inspect (Runtime module namespace reference)
- BWAutoImport - **IMPORTS** -> collections (Runtime module namespace reference)
- BWAutoImport.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)