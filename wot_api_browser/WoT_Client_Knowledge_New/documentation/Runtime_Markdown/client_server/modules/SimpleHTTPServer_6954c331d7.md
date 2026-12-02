# SimpleHTTPServer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/SimpleHTTPServer
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:05

## Objects

### SimpleHTTPServer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/SimpleHTTPServer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseHTTPServer", 
    "SimpleHTTPRequestHandler", 
    "StringIO", 
    "cgi", 
    "mimetypes", 
    "os", 
    "posixpath", 
    "shutil", 
    "sys", 
    "test", 
    "urllib", 
    "urlparse"
  ]
}

**Additional Topics:** Equipment and Consumables

### SimpleHTTPServer.SimpleHTTPRequestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "copyfile", 
    "do_GET", 
    "do_HEAD", 
    "extensions_map", 
    "guess_type", 
    "list_directory", 
    "send_head", 
    "server_version", 
    "translate_path"
  ], 
  "bases": [
    "BaseHTTPServer.BaseHTTPRequestHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### SimpleHTTPServer.SimpleHTTPRequestHandler.copyfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, outputfile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### SimpleHTTPServer.SimpleHTTPRequestHandler.do_GET

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### SimpleHTTPServer.SimpleHTTPRequestHandler.do_HEAD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### SimpleHTTPServer.SimpleHTTPRequestHandler.guess_type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### SimpleHTTPServer.SimpleHTTPRequestHandler.list_directory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Missions and Objectives

### SimpleHTTPServer.SimpleHTTPRequestHandler.send_head

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### SimpleHTTPServer.SimpleHTTPRequestHandler.translate_path

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Missions and Objectives

### SimpleHTTPServer.StringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### SimpleHTTPServer.test

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (HandlerClass=SimpleHTTPServer.SimpleHTTPRequestHandler, ServerClass=BaseHTTPServer.HTTPServer)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- SimpleHTTPServer - **IMPORTS** -> cgi (Runtime module namespace reference)
- SimpleHTTPServer - **IMPORTS** -> sys (Runtime module namespace reference)
- SimpleHTTPServer - **IMPORTS** -> mimetypes (Runtime module namespace reference)
- SimpleHTTPServer - **IMPORTS** -> shutil (Runtime module namespace reference)
- SimpleHTTPServer - **IMPORTS** -> posixpath (Runtime module namespace reference)
- SimpleHTTPServer.SimpleHTTPRequestHandler - **INHERITS** -> BaseHTTPServer.BaseHTTPRequestHandler (Runtime class __bases__)
- SimpleHTTPServer.SimpleHTTPRequestHandler - **DECLARES_METHOD** -> SimpleHTTPServer.SimpleHTTPRequestHandler.guess_type (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler - **DECLARES_METHOD** -> SimpleHTTPServer.SimpleHTTPRequestHandler.copyfile (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler - **DECLARES_METHOD** -> SimpleHTTPServer.SimpleHTTPRequestHandler.do_HEAD (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler - **DECLARES_METHOD** -> SimpleHTTPServer.SimpleHTTPRequestHandler.list_directory (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler - **DECLARES_METHOD** -> SimpleHTTPServer.SimpleHTTPRequestHandler.translate_path (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler - **DECLARES_METHOD** -> SimpleHTTPServer.SimpleHTTPRequestHandler.do_GET (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler - **DECLARES_METHOD** -> SimpleHTTPServer.SimpleHTTPRequestHandler.send_head (Runtime class dictionary)
- SimpleHTTPServer - **IMPORTS** -> urllib (Runtime module namespace reference)
- SimpleHTTPServer - **IMPORTS** -> urlparse (Runtime module namespace reference)
- SimpleHTTPServer - **IMPORTS** -> BaseHTTPServer (Runtime module namespace reference)
- SimpleHTTPServer - **IMPORTS** -> os (Runtime module namespace reference)