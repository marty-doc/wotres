# BaseHTTPServer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/BaseHTTPServer
- **Objects:** 25
- **Updated:** 2026-12-02 10:56:43

## Objects

### BaseHTTPServer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/BaseHTTPServer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseHTTPRequestHandler", 
    "DEFAULT_ERROR_CONTENT_TYPE", 
    "DEFAULT_ERROR_MESSAGE", 
    "HTTPServer", 
    "SocketServer", 
    "_quote_html", 
    "catch_warnings", 
    "filterwarnings", 
    "mimetools", 
    "socket", 
    "sys", 
    "test", 
    "time"
  ]
}

**Additional Topics:** Equipment and Consumables

### BaseHTTPServer.BaseHTTPRequestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "MessageClass", 
    "address_string", 
    "date_time_string", 
    "default_request_version", 
    "end_headers", 
    "error_content_type", 
    "error_message_format", 
    "handle", 
    "handle_one_request", 
    "log_date_time_string", 
    "log_error", 
    "log_message", 
    "log_request", 
    "monthname", 
    "parse_request", 
    "protocol_version", 
    "responses", 
    "send_error", 
    "send_header", 
    "send_response", 
    "server_version", 
    "sys_version", 
    "version_string", 
    "weekdayname"
  ], 
  "bases": [
    "SocketServer.StreamRequestHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.MessageClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.address_string

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.date_time_string

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.end_headers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.handle_one_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.log_date_time_string

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.log_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, format, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.log_message

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, format, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.log_request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.parse_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.send_error

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.send_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyword, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.BaseHTTPRequestHandler.send_response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.version_string

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### BaseHTTPServer.DEFAULT_ERROR_CONTENT_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

text/html

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### BaseHTTPServer.DEFAULT_ERROR_MESSAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<head>
<title>Error response</title>
</head>
<body>
<h1>Error response</h1>
<p>Error code %(code)d.
<p>Message: %(message)s.
<p>Error code explanation: %(code)s = %(explain)s.
</body>


**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### BaseHTTPServer.HTTPServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "allow_reuse_address", 
    "server_bind"
  ], 
  "bases": [
    "SocketServer.TCPServer"
  ]
}

**Additional Topics:** Equipment and Consumables

### BaseHTTPServer.HTTPServer.server_bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BaseHTTPServer.HTTPServer"
}

**Additional Topics:** Equipment and Consumables

### BaseHTTPServer._quote_html

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (html)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### BaseHTTPServer.catch_warnings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### BaseHTTPServer.filterwarnings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### BaseHTTPServer.test

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (HandlerClass=BaseHTTPServer.BaseHTTPRequestHandler, ServerClass=BaseHTTPServer.HTTPServer, protocol=HTTP/1.0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- BaseHTTPServer - **IMPORTS** -> mimetools (Runtime module namespace reference)
- BaseHTTPServer - **IMPORTS** -> socket (Runtime module namespace reference)
- BaseHTTPServer.catch_warnings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BaseHTTPServer - **IMPORTS** -> sys (Runtime module namespace reference)
- BaseHTTPServer.HTTPServer - **INHERITS** -> SocketServer.TCPServer (Runtime class __bases__)
- BaseHTTPServer.HTTPServer - **DECLARES_METHOD** -> BaseHTTPServer.HTTPServer.server_bind (Runtime class dictionary)
- BaseHTTPServer - **IMPORTS** -> time (Runtime module namespace reference)
- BaseHTTPServer.BaseHTTPRequestHandler - **INHERITS** -> SocketServer.StreamRequestHandler (Runtime class __bases__)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.handle (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.parse_request (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.date_time_string (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.version_string (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.address_string (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.log_date_time_string (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.log_request (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.log_message (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.send_header (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.MessageClass (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.end_headers (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.send_response (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.send_error (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.log_error (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler - **DECLARES_METHOD** -> BaseHTTPServer.BaseHTTPRequestHandler.handle_one_request (Runtime class dictionary)
- BaseHTTPServer - **IMPORTS** -> SocketServer (Runtime module namespace reference)