# CGIHTTPServer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/CGIHTTPServer
- **Objects:** 13
- **Updated:** 2026-12-02 10:56:45

## Objects

### CGIHTTPServer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/CGIHTTPServer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseHTTPServer", 
    "CGIHTTPRequestHandler", 
    "SimpleHTTPServer", 
    "_url_collapse_path", 
    "copy", 
    "executable", 
    "nobody", 
    "nobody_uid", 
    "os", 
    "select", 
    "sys", 
    "test", 
    "urllib"
  ]
}

**Additional Topics:** Equipment and Consumables

### CGIHTTPServer.CGIHTTPRequestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "cgi_directories", 
    "do_POST", 
    "have_fork", 
    "have_popen2", 
    "have_popen3", 
    "is_cgi", 
    "is_executable", 
    "is_python", 
    "rbufsize", 
    "run_cgi", 
    "send_head"
  ], 
  "bases": [
    "SimpleHTTPServer.SimpleHTTPRequestHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### CGIHTTPServer.CGIHTTPRequestHandler.do_POST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### CGIHTTPServer.CGIHTTPRequestHandler.is_cgi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### CGIHTTPServer.CGIHTTPRequestHandler.is_executable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### CGIHTTPServer.CGIHTTPRequestHandler.is_python

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### CGIHTTPServer.CGIHTTPRequestHandler.run_cgi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### CGIHTTPServer.CGIHTTPRequestHandler.send_head

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### CGIHTTPServer._url_collapse_path

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### CGIHTTPServer.executable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### CGIHTTPServer.nobody

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Equipment and Consumables

### CGIHTTPServer.nobody_uid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### CGIHTTPServer.test

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (HandlerClass=CGIHTTPServer.CGIHTTPRequestHandler, ServerClass=BaseHTTPServer.HTTPServer)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- CGIHTTPServer - **IMPORTS** -> copy (Runtime module namespace reference)
- CGIHTTPServer - **IMPORTS** -> SimpleHTTPServer (Runtime module namespace reference)
- CGIHTTPServer - **IMPORTS** -> urllib (Runtime module namespace reference)
- CGIHTTPServer - **IMPORTS** -> sys (Runtime module namespace reference)
- CGIHTTPServer - **IMPORTS** -> BaseHTTPServer (Runtime module namespace reference)
- CGIHTTPServer - **IMPORTS** -> os (Runtime module namespace reference)
- CGIHTTPServer - **IMPORTS** -> select (Runtime module namespace reference)
- CGIHTTPServer.CGIHTTPRequestHandler - **INHERITS** -> SimpleHTTPServer.SimpleHTTPRequestHandler (Runtime class __bases__)
- CGIHTTPServer.CGIHTTPRequestHandler - **DECLARES_METHOD** -> CGIHTTPServer.CGIHTTPRequestHandler.is_cgi (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler - **DECLARES_METHOD** -> CGIHTTPServer.CGIHTTPRequestHandler.send_head (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler - **DECLARES_METHOD** -> CGIHTTPServer.CGIHTTPRequestHandler.is_executable (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler - **DECLARES_METHOD** -> CGIHTTPServer.CGIHTTPRequestHandler.is_python (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler - **DECLARES_METHOD** -> CGIHTTPServer.CGIHTTPRequestHandler.do_POST (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler - **DECLARES_METHOD** -> CGIHTTPServer.CGIHTTPRequestHandler.run_cgi (Runtime class dictionary)