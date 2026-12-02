# helpers.http

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.http
- **Objects:** 60
- **Updated:** 2026-12-02 11:18:16

## Objects

### helpers.http

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/http/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BaseHandler", 
    "HTTPError", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Request", 
    "URLError", 
    "_CLIENT_VERSION", 
    "_DEFAULT_TIMEOUT", 
    "_HAS_DATA_RESPONSE_CODES", 
    "_HttpConnResponse", 
    "_HttpResponse", 
    "_IS_NOT_MODIFIED", 
    "_NotModifiedHandler", 
    "_VALID_RESPONSE", 
    "_VALID_RESPONSE_CODES", 
    "_getClientVersion", 
    "absolute_import", 
    "addinfourl", 
    "build_opener", 
    "feedparser", 
    "formatdate", 
    "getFullClientVersion", 
    "openPage", 
    "openUrl", 
    "parsedate", 
    "time_utils", 
    "url_formatters"
  ]
}

### helpers.http.BaseHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "add_parent", 
    "close", 
    "handler_order"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers

### helpers.http.BaseHandler.add_parent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self_, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.BaseHandler"
}

**Additional Topics:** Events and Handlers

### helpers.http.BaseHandler.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.BaseHandler"
}

**Additional Topics:** Events and Handlers

### helpers.http.HTTPError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HTTPError__super_init", 
    "info", 
    "reason"
  ], 
  "bases": [
    "urllib2.URLError", 
    "urllib.addinfourl"
  ]
}

### helpers.http.HTTPError._HTTPError__super_init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.HTTPError"
}

### helpers.http.HTTPError.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.HTTPError"
}

### helpers.http.HTTPError.reason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.http.HTTPError"
}

### helpers.http.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.http.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.http.Request

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "add_data", 
    "add_header", 
    "add_unredirected_header", 
    "get_data", 
    "get_full_url", 
    "get_header", 
    "get_host", 
    "get_method", 
    "get_origin_req_host", 
    "get_selector", 
    "get_type", 
    "has_data", 
    "has_header", 
    "has_proxy", 
    "header_items", 
    "is_unverifiable", 
    "set_proxy"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.add_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.add_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.add_unredirected_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.get_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.get_full_url

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.get_header

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.get_host

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.get_method

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.get_origin_req_host

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.get_selector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.get_type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.has_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.has_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.has_proxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.header_items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.is_unverifiable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.Request.set_proxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.Request"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.http.URLError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### helpers.http._DEFAULT_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling

### helpers.http._HttpConnResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getCode", 
    "_getHeader", 
    "_readData"
  ], 
  "bases": [
    "helpers.http._HttpResponse"
  ]
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpConnResponse._getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpConnResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpConnResponse._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpConnResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpConnResponse._readData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpConnResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_getCode", 
    "_getHeader", 
    "_readData", 
    "getData", 
    "getExpires", 
    "getLastModified", 
    "hasData", 
    "isNotModified", 
    "isValid", 
    "willClose"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse._getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse._readData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse.getExpires

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse.getLastModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse.hasData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse.isNotModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._HttpResponse.willClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._HttpResponse"
}

**Additional Topics:** Client-Server Communication

### helpers.http._IS_NOT_MODIFIED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

304

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.http._NotModifiedHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "http_error_304"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Events and Handlers

### helpers.http._NotModifiedHandler.http_error_304

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, message, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http._NotModifiedHandler"
}

**Additional Topics:** Events and Handlers

### helpers.http._VALID_RESPONSE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication

### helpers.http._getClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.http.addinfourl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getcode", 
    "geturl", 
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### helpers.http.addinfourl.getcode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.addinfourl"
}

### helpers.http.addinfourl.geturl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.addinfourl"
}

### helpers.http.addinfourl.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.http.addinfourl"
}

### helpers.http.build_opener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*handlers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.http.formatdate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.http.getFullClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.http.openPage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.http.openUrl

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.http.parsedate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (httpDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.http - **IMPORTS** -> helpers.http.url_formatters (Runtime module namespace reference)
- helpers.http.BaseHandler - **DECLARES_METHOD** -> helpers.http.BaseHandler.close (Runtime class dictionary)
- helpers.http.BaseHandler - **DECLARES_METHOD** -> helpers.http.BaseHandler.add_parent (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.set_proxy (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.get_host (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.is_unverifiable (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.get_data (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.add_data (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.header_items (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.get_header (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.has_proxy (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.add_header (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.get_type (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.get_selector (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.get_full_url (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.add_unredirected_header (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.get_origin_req_host (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.has_header (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.get_method (Runtime class dictionary)
- helpers.http.Request - **DECLARES_METHOD** -> helpers.http.Request.has_data (Runtime class dictionary)
- helpers.http - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- helpers.http.addinfourl - **INHERITS** -> urllib.addbase (Runtime class __bases__)
- helpers.http.addinfourl - **DECLARES_METHOD** -> helpers.http.addinfourl.info (Runtime class dictionary)
- helpers.http.addinfourl - **DECLARES_METHOD** -> helpers.http.addinfourl.geturl (Runtime class dictionary)
- helpers.http.addinfourl - **DECLARES_METHOD** -> helpers.http.addinfourl.getcode (Runtime class dictionary)
- helpers.http.HTTPError - **INHERITS** -> urllib2.URLError (Runtime class __bases__)
- helpers.http.HTTPError - **INHERITS** -> urllib.addinfourl (Runtime class __bases__)
- helpers.http.HTTPError - **DECLARES_METHOD** -> helpers.http.HTTPError.info (Runtime class dictionary)
- helpers.http.HTTPError - **DECLARES_PROPERTY** -> helpers.http.HTTPError.reason (Runtime property descriptor)
- helpers.http.HTTPError - **DECLARES_METHOD** -> helpers.http.HTTPError._HTTPError__super_init (Runtime class dictionary)
- helpers.http._HttpConnResponse - **INHERITS** -> helpers.http._HttpResponse (Runtime class __bases__)
- helpers.http._HttpConnResponse - **DECLARES_METHOD** -> helpers.http._HttpConnResponse._getCode (Runtime class dictionary)
- helpers.http._HttpConnResponse - **DECLARES_METHOD** -> helpers.http._HttpConnResponse._readData (Runtime class dictionary)
- helpers.http._HttpConnResponse - **DECLARES_METHOD** -> helpers.http._HttpConnResponse._getHeader (Runtime class dictionary)
- helpers.http._HttpResponse - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse._readData (Runtime class dictionary)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse._getHeader (Runtime class dictionary)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse.isValid (Runtime class dictionary)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse._getCode (Runtime class dictionary)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse.getExpires (Runtime class dictionary)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse.getLastModified (Runtime class dictionary)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse.hasData (Runtime class dictionary)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse.willClose (Runtime class dictionary)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse.getData (Runtime class dictionary)
- helpers.http._HttpResponse - **DECLARES_METHOD** -> helpers.http._HttpResponse.isNotModified (Runtime class dictionary)
- helpers.http - **IMPORTS** -> helpers.feedparser (Runtime module namespace reference)
- helpers.http._NotModifiedHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- helpers.http._NotModifiedHandler - **DECLARES_METHOD** -> helpers.http._NotModifiedHandler.http_error_304 (Runtime class dictionary)
- helpers.http.URLError - **INHERITS** -> exceptions.IOError (Runtime class __bases__)