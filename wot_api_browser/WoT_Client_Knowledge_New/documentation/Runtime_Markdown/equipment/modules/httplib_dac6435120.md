# httplib

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/httplib
- **Objects:** 153
- **Updated:** 2026-12-02 11:20:00

## Objects

### httplib

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/httplib.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 102, 
  "attribute_names": [
    "ACCEPTED", 
    "BAD_GATEWAY", 
    "BAD_REQUEST", 
    "BadStatusLine", 
    "CONFLICT", 
    "CONTINUE", 
    "CREATED", 
    "CannotSendHeader", 
    "CannotSendRequest", 
    "EXPECTATION_FAILED", 
    "FAILED_DEPENDENCY", 
    "FORBIDDEN", 
    "FOUND", 
    "FakeSocket", 
    "GATEWAY_TIMEOUT", 
    "GONE", 
    "HTTP", 
    "HTTPConnection", 
    "HTTPException", 
    "HTTPMessage", 
    "HTTPResponse", 
    "HTTPS", 
    "HTTPSConnection", 
    "HTTPS_PORT", 
    "HTTP_PORT", 
    "HTTP_VERSION_NOT_SUPPORTED", 
    "IM_USED", 
    "INSUFFICIENT_STORAGE", 
    "INTERNAL_SERVER_ERROR", 
    "ImproperConnectionState", 
    "IncompleteRead", 
    "InvalidURL", 
    "LENGTH_REQUIRED", 
    "LOCKED", 
    "LineAndFileWrapper", 
    "LineTooLong", 
    "MAXAMOUNT", 
    "METHOD_NOT_ALLOWED", 
    "MOVED_PERMANENTLY", 
    "MULTIPLE_CHOICES", 
    "MULTI_STATUS", 
    "NON_AUTHORITATIVE_INFORMATION", 
    "NOT_ACCEPTABLE", 
    "NOT_EXTENDED", 
    "NOT_FOUND", 
    "NOT_IMPLEMENTED", 
    "NOT_MODIFIED", 
    "NO_CONTENT", 
    "NotConnected", 
    "OK", 
    "PARTIAL_CONTENT", 
    "PAYMENT_REQUIRED", 
    "PRECONDITION_FAILED", 
    "PROCESSING", 
    "PROXY_AUTHENTICATION_REQUIRED", 
    "REQUESTED_RANGE_NOT_SATISFIABLE", 
    "REQUEST_ENTITY_TOO_LARGE", 
    "REQUEST_TIMEOUT", 
    "REQUEST_URI_TOO_LONG", 
    "RESET_CONTENT", 
    "ResponseNotReady", 
    "SEE_OTHER", 
    "SERVICE_UNAVAILABLE", 
    "SWITCHING_PROTOCOLS", 
    "StringIO", 
    "TEMPORARY_REDIRECT", 
    "UNAUTHORIZED", 
    "UNPROCESSABLE_ENTITY", 
    "UNSUPPORTED_MEDIA_TYPE", 
    "UPGRADE_REQUIRED", 
    "USE_PROXY", 
    "UnimplementedFileMode", 
    "UnknownProtocol", 
    "UnknownTransferEncoding", 
    "_CS_IDLE", 
    "_CS_REQ_SENT", 
    "_CS_REQ_STARTED", 
    "_MAXHEADERS", 
    "_MAXLINE", 
    "_METHODS_EXPECTING_BODY", 
    "_UNKNOWN", 
    "_contains_disallowed_url_pchar_re", 
    "_is_illegal_header_value", 
    "_is_legal_header_name", 
    "array", 
    "error", 
    "mimetools", 
    "os", 
    "py3kwarning", 
    "re", 
    "responses", 
    "socket", 
    "ssl", 
    "urlsplit", 
    "warnings"
  ]
}

### httplib.ACCEPTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

202

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.BAD_GATEWAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

502

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.BAD_REQUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### httplib.BadStatusLine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### httplib.CONFLICT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

409

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.CONTINUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.CREATED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

201

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.CannotSendHeader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "httplib.ImproperConnectionState"
  ]
}

### httplib.CannotSendRequest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "httplib.ImproperConnectionState"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### httplib.EXPECTATION_FAILED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

417

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.FAILED_DEPENDENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

424

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.FORBIDDEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

403

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.FOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

302

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.FakeSocket

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sock, sslobj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Networking and Protocols

### httplib.GATEWAY_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

504

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Timers and Scheduling

### httplib.GONE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

410

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.HTTP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_connection_class", 
    "_http_vsn", 
    "_http_vsn_str", 
    "_setup", 
    "close", 
    "connect", 
    "debuglevel", 
    "getfile", 
    "getreply"
  ], 
  "bases": []
}

### httplib.HTTP._connection_class

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTP"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTP._setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTP"
}

### httplib.HTTP.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTP"
}

### httplib.HTTP.connect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTP"
}

### httplib.HTTP.getfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTP"
}

### httplib.HTTP.getreply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTP"
}

### httplib.HTTPConnection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_encode_request", 
    "_get_hostport", 
    "_http_vsn", 
    "_http_vsn_str", 
    "_output", 
    "_send_output", 
    "_send_request", 
    "_set_content_length", 
    "_tunnel", 
    "_validate_host", 
    "_validate_path", 
    "auto_open", 
    "close", 
    "connect", 
    "debuglevel", 
    "default_port", 
    "endheaders", 
    "getresponse", 
    "putheader", 
    "putrequest", 
    "request", 
    "response_class", 
    "send", 
    "set_debuglevel", 
    "set_tunnel", 
    "strict"
  ], 
  "bases": []
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection._encode_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Networking and Protocols

### httplib.HTTPConnection._get_hostport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host, port)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection._output

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection._send_output

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection._send_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, url, body, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Networking and Protocols

### httplib.HTTPConnection._set_content_length

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, body, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection._tunnel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection._validate_host

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols, Security and Validation

### httplib.HTTPConnection._validate_path

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** File System and Packages, Networking and Protocols, Security and Validation

### httplib.HTTPConnection.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection.endheaders

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection.getresponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### httplib.HTTPConnection.putheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, *values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection.putrequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Networking and Protocols

### httplib.HTTPConnection.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Networking and Protocols

### httplib.HTTPConnection.response_class

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### httplib.HTTPConnection.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPConnection.set_debuglevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Logging and Diagnostics, Networking and Protocols

### httplib.HTTPConnection.set_tunnel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### httplib.HTTPMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addcontinue", 
    "addheader", 
    "readheaders"
  ], 
  "bases": [
    "mimetools.Message"
  ]
}

### httplib.HTTPMessage.addcontinue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, more)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPMessage"
}

### httplib.HTTPMessage.addheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPMessage"
}

### httplib.HTTPMessage.readheaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPMessage"
}

### httplib.HTTPResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_check_close", 
    "_read_chunked", 
    "_read_status", 
    "_safe_read", 
    "begin", 
    "close", 
    "fileno", 
    "getheader", 
    "getheaders", 
    "isclosed", 
    "read"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse._check_close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse._read_chunked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse._read_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse._safe_read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse.begin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse.fileno

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse.getheader

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse.getheaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse.isclosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPResponse.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPResponse"
}

**Additional Topics:** Client-Server Communication

### httplib.HTTPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_connection_class"
  ], 
  "bases": [
    "httplib.HTTP"
  ]
}

### httplib.HTTPS._connection_class

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPS"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPSConnection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "connect", 
    "default_port"
  ], 
  "bases": [
    "httplib.HTTPConnection"
  ]
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPSConnection.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.HTTPSConnection"
}

**Additional Topics:** Networking and Protocols

### httplib.HTTPS_PORT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

443

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.HTTP_PORT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

80

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.HTTP_VERSION_NOT_SUPPORTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

505

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.IM_USED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

226

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.INSUFFICIENT_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

507

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.INTERNAL_SERVER_ERROR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication

### httplib.ImproperConnectionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

**Additional Topics:** Networking and Protocols

### httplib.IncompleteRead

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### httplib.InvalidURL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### httplib.LENGTH_REQUIRED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

411

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.LOCKED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

423

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.LineAndFileWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_done", 
    "read", 
    "readline", 
    "readlines"
  ], 
  "bases": []
}

### httplib.LineAndFileWrapper._done

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.LineAndFileWrapper"
}

### httplib.LineAndFileWrapper.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.LineAndFileWrapper"
}

### httplib.LineAndFileWrapper.readline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.LineAndFileWrapper"
}

### httplib.LineAndFileWrapper.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.LineAndFileWrapper"
}

### httplib.LineTooLong

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### httplib.MAXAMOUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1048576

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.METHOD_NOT_ALLOWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

405

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.MOVED_PERMANENTLY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

301

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.MULTIPLE_CHOICES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

300

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.MULTI_STATUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

207

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.NON_AUTHORITATIVE_INFORMATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

203

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Security and Validation

### httplib.NOT_ACCEPTABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

406

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.NOT_EXTENDED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

510

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.NOT_FOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

404

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.NOT_IMPLEMENTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

501

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.NOT_MODIFIED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

304

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.NO_CONTENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

204

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.NotConnected

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### httplib.OK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.PARTIAL_CONTENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

206

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.PAYMENT_REQUIRED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

402

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.PRECONDITION_FAILED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

412

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.PROCESSING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

102

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Platform and System Integration

### httplib.PROXY_AUTHENTICATION_REQUIRED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

407

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Security and Validation

### httplib.REQUESTED_RANGE_NOT_SATISFIABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

416

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### httplib.REQUEST_ENTITY_TOO_LARGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

413

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Missions and Objectives

### httplib.REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

408

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Timers and Scheduling

### httplib.REQUEST_URI_TOO_LONG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

414

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### httplib.RESET_CONTENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

205

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.ResponseNotReady

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "httplib.ImproperConnectionState"
  ]
}

**Additional Topics:** Client-Server Communication

### httplib.SEE_OTHER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

303

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.SERVICE_UNAVAILABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

503

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.SWITCHING_PROTOCOLS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

101

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Networking and Protocols

### httplib.StringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### httplib.TEMPORARY_REDIRECT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

307

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.UNAUTHORIZED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

401

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Security and Validation

### httplib.UNPROCESSABLE_ENTITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

422

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Platform and System Integration

### httplib.UNSUPPORTED_MEDIA_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

415

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.UPGRADE_REQUIRED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

426

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.USE_PROXY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

305

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib.UnimplementedFileMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### httplib.UnknownProtocol

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

**Additional Topics:** Networking and Protocols

### httplib.UnknownTransferEncoding

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### httplib._CS_IDLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Idle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### httplib._CS_REQ_SENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Request-sent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### httplib._CS_REQ_STARTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Request-started

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### httplib._MAXHEADERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib._MAXLINE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

65536

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### httplib._UNKNOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UNKNOWN

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### httplib._is_illegal_header_value

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

search(string[, pos[, endpos]]) --> match object or None.
    Scan through string looking for a match, and return a corresponding
    match object instance. Return None if no position in the string matches.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### httplib._is_legal_header_name

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### httplib.array

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

array(typecode [, initializer]) -> array

Return a new array whose items are restricted by typecode, and
initialized from the optional initializer value, which must be a list,
string or iterable over elements of the appropriate type.

Arrays represent basic values and behave very much like lists, except
the type of objects stored in them is constrained.

Methods:

append() -- append a new item to the end of the array
buffer_info() -- return information giving the current memory info
byteswap() -- byteswap all the items of the array
count() -- return number of occurrences of an object
extend() -- extend array by appending multiple elements from an iterable
fromfile() -- read items from a file object
fromlist() -- append items from the list
fromstring() -- append items from the string
index() -- return index of first occurrence of an object
insert() -- insert a new item into the array at a provided position
pop() -- remove and return item (default last)
read() -- DEPRECATED, use fromfile()
remove() -- remove first occurrence of an object
reverse() -- reverse the order of the items in the array
tofile() -- write all items to a file object
tolist() -- return the array converted to an ordinary list
tostring() -- return the array converted to a string
write() -- DEPRECATED, use tofile()

Attributes:

typecode -- the typecode character used to create the array
itemsize -- the length in bytes of one array item

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "append", 
    "buffer_info", 
    "byteswap", 
    "count", 
    "extend", 
    "fromfile", 
    "fromlist", 
    "fromstring", 
    "fromunicode", 
    "index", 
    "insert", 
    "itemsize", 
    "pop", 
    "read", 
    "remove", 
    "reverse", 
    "tofile", 
    "tolist", 
    "tostring", 
    "tounicode", 
    "typecode", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### httplib.array.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(x)

Append new value x to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.buffer_info

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

buffer_info() -> (address, length)

Return a tuple (address, length) giving the current memory address and
the length in items of the buffer used to hold array's contents
The length should be multiplied by the itemsize attribute to calculate
the buffer length in bytes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

**Additional Topics:** XML and Game Configuration

### httplib.array.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

byteswap()

Byteswap all items of the array.  If the items in the array are not 1, 2,
4, or 8 bytes in size, RuntimeError is raised.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(x)

Return number of occurrences of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(array or iterable)

 Append items to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.fromfile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

**Additional Topics:** Client-Server Communication

### httplib.array.fromlist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromlist(list)

Append items to array from list.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.fromstring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromstring(string)

Appends items from the string, interpreting it as an array of machine
values,as if it had been read from a file using the fromfile() method).

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.fromunicode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromunicode(ustr)

Extends this array with data from the unicode string ustr.
The array must be a type 'u' array; otherwise a ValueError
is raised.  Use array.fromstring(ustr.decode(...)) to
append Unicode data to an array of some other type.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

**Additional Topics:** Localization and Text

### httplib.array.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

index(x)

Return index of first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(i,x)

Insert a new item x into the array before position i.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop([i])

Return the i-th element and delete it from the array. i defaults to -1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

**Additional Topics:** Client-Server Communication

### httplib.array.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(x)

Remove the first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reverse()

Reverse the order of the items in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.tofile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

**Additional Topics:** Client-Server Communication

### httplib.array.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tolist() -> list

Convert array to an ordinary list with the same items.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.tostring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tostring() -> string

Convert the array to an array of machine values and return the string
representation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

### httplib.array.tounicode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tounicode() -> unicode

Convert the array to a unicode string.  The array must be
a type 'u' array; otherwise a ValueError is raised.  Use
array.tostring().decode() to obtain a unicode string from
an array of some other type.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

**Additional Topics:** Localization and Text

### httplib.array.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "httplib.array"
}

**Additional Topics:** Client-Server Communication

### httplib.error

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### httplib.py3kwarning

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### httplib.urlsplit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- httplib - **IMPORTS** -> mimetools (Runtime module namespace reference)
- httplib.HTTP - **DECLARES_METHOD** -> httplib.HTTP.connect (Runtime class dictionary)
- httplib.HTTP - **DECLARES_METHOD** -> httplib.HTTP.getreply (Runtime class dictionary)
- httplib.HTTP - **DECLARES_METHOD** -> httplib.HTTP.close (Runtime class dictionary)
- httplib.HTTP - **DECLARES_METHOD** -> httplib.HTTP.getfile (Runtime class dictionary)
- httplib.HTTP - **DECLARES_METHOD** -> httplib.HTTP._setup (Runtime class dictionary)
- httplib.HTTP - **DECLARES_METHOD** -> httplib.HTTP._connection_class (Runtime class dictionary)
- httplib.CannotSendRequest - **INHERITS** -> httplib.ImproperConnectionState (Runtime class __bases__)
- httplib.LineTooLong - **INHERITS** -> httplib.HTTPException (Runtime class __bases__)
- httplib.CannotSendHeader - **INHERITS** -> httplib.ImproperConnectionState (Runtime class __bases__)
- httplib.BadStatusLine - **INHERITS** -> httplib.HTTPException (Runtime class __bases__)
- httplib.UnknownProtocol - **INHERITS** -> httplib.HTTPException (Runtime class __bases__)
- httplib.IncompleteRead - **INHERITS** -> httplib.HTTPException (Runtime class __bases__)
- httplib.array - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- httplib.array - **DECLARES_METHOD** -> httplib.array.fromlist (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.tounicode (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.reverse (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.index (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.read (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.pop (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.tofile (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.tostring (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.remove (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.extend (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.fromunicode (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.append (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.count (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.buffer_info (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.fromstring (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.insert (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.write (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.tolist (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.byteswap (Runtime class dictionary)
- httplib.array - **DECLARES_METHOD** -> httplib.array.fromfile (Runtime class dictionary)
- httplib.HTTPException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- httplib.InvalidURL - **INHERITS** -> httplib.HTTPException (Runtime class __bases__)
- httplib.error - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- httplib - **IMPORTS** -> re (Runtime module namespace reference)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse._check_close (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse.getheaders (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse.fileno (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse.read (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse.getheader (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse._read_chunked (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse.begin (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse.isclosed (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse._read_status (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse._safe_read (Runtime class dictionary)
- httplib.HTTPResponse - **DECLARES_METHOD** -> httplib.HTTPResponse.close (Runtime class dictionary)
- httplib - **IMPORTS** -> warnings (Runtime module namespace reference)
- httplib.ResponseNotReady - **INHERITS** -> httplib.ImproperConnectionState (Runtime class __bases__)
- httplib.UnknownTransferEncoding - **INHERITS** -> httplib.HTTPException (Runtime class __bases__)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection._set_content_length (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection._encode_request (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.putheader (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection._send_output (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.set_debuglevel (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection._get_hostport (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.connect (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.close (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection._validate_host (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection._validate_path (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection._tunnel (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.request (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.send (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.set_tunnel (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.getresponse (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection._output (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection._send_request (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.response_class (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.putrequest (Runtime class dictionary)
- httplib.HTTPConnection - **DECLARES_METHOD** -> httplib.HTTPConnection.endheaders (Runtime class dictionary)
- httplib.NotConnected - **INHERITS** -> httplib.HTTPException (Runtime class __bases__)
- httplib.UnimplementedFileMode - **INHERITS** -> httplib.HTTPException (Runtime class __bases__)
- httplib.LineAndFileWrapper - **DECLARES_METHOD** -> httplib.LineAndFileWrapper._done (Runtime class dictionary)
- httplib.LineAndFileWrapper - **DECLARES_METHOD** -> httplib.LineAndFileWrapper.read (Runtime class dictionary)
- httplib.LineAndFileWrapper - **DECLARES_METHOD** -> httplib.LineAndFileWrapper.readline (Runtime class dictionary)
- httplib.LineAndFileWrapper - **DECLARES_METHOD** -> httplib.LineAndFileWrapper.readlines (Runtime class dictionary)
- httplib - **IMPORTS** -> socket (Runtime module namespace reference)
- httplib - **IMPORTS** -> ssl (Runtime module namespace reference)
- httplib.HTTPS - **INHERITS** -> httplib.HTTP (Runtime class __bases__)
- httplib.HTTPS - **DECLARES_METHOD** -> httplib.HTTPS._connection_class (Runtime class dictionary)
- httplib.ImproperConnectionState - **INHERITS** -> httplib.HTTPException (Runtime class __bases__)
- httplib.HTTPMessage - **INHERITS** -> mimetools.Message (Runtime class __bases__)
- httplib.HTTPMessage - **DECLARES_METHOD** -> httplib.HTTPMessage.readheaders (Runtime class dictionary)
- httplib.HTTPMessage - **DECLARES_METHOD** -> httplib.HTTPMessage.addcontinue (Runtime class dictionary)
- httplib.HTTPMessage - **DECLARES_METHOD** -> httplib.HTTPMessage.addheader (Runtime class dictionary)
- httplib.HTTPSConnection - **INHERITS** -> httplib.HTTPConnection (Runtime class __bases__)
- httplib.HTTPSConnection - **DECLARES_METHOD** -> httplib.HTTPSConnection.connect (Runtime class dictionary)
- httplib - **IMPORTS** -> os (Runtime module namespace reference)