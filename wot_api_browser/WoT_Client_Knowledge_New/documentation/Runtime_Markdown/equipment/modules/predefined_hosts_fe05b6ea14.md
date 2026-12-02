# predefined_hosts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/predefined_hosts
- **Objects:** 123
- **Updated:** 2026-12-02 11:22:30

## Objects

### predefined_hosts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/predefined_hosts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_ENABLED", 
    "AUTO_LOGIN_QUERY_STATE", 
    "AUTO_LOGIN_QUERY_TIMEOUT", 
    "AUTO_LOGIN_QUERY_URL", 
    "BigWorld", 
    "BitmaskHelper", 
    "CSIS_ACTION", 
    "CSIS_REQUEST_TIMEOUT", 
    "CSIS_REQUEST_TIMER", 
    "Event", 
    "EventManager", 
    "HOST_AVAILABILITY", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "LOG_WARNING", 
    "ONE_MINUTE", 
    "PING_STATUSES", 
    "PingData", 
    "REQUEST_RATE", 
    "ResMgr", 
    "UNDEFINED_PING_VAL", 
    "_CSISRequestWorker", 
    "_CSISResponseParser", 
    "_DEFAULT_PING_DATA", 
    "_DEFINED_PING_VAL", 
    "_HostItem", 
    "_LOW_PING_BOUNDARY_VAL", 
    "_LoginAppUrlIterator", 
    "_NORM_PING_BOUNDARY_VAL", 
    "_PING_COOLDOWN_TIME", 
    "_PING_FORCE_COOLDOWN_TIME", 
    "_PingRequester", 
    "_PreDefinedHostList", 
    "_createDefaultCSISResponse", 
    "_csisQueryMutex", 
    "_getCSISWorker", 
    "_getPingStatus", 
    "_isReplay", 
    "absolute_import", 
    "constants", 
    "g_preDefinedHosts", 
    "getHostURL", 
    "i18n", 
    "namedtuple", 
    "operator", 
    "parse", 
    "random", 
    "request", 
    "threading", 
    "time", 
    "viewitems"
  ]
}

### predefined_hosts.AUTO_LOGIN_QUERY_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### predefined_hosts.AUTO_LOGIN_QUERY_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COMPLETED", 
    "CSIS_RESPONSE_RECEIVED", 
    "DEFAULT", 
    "PING_PERFORMED", 
    "START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.AUTO_LOGIN_QUERY_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Timers and Scheduling

### predefined_hosts.AUTO_LOGIN_QUERY_URL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

auto.login.app:0000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### predefined_hosts.BitmaskHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.BitmaskHelper"
}

### predefined_hosts.CSIS_ACTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "AUTO_LOGIN_REQUEST", 
    "DEFAULT", 
    "UPDATE_ON_TIME"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### predefined_hosts.CSIS_REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Timers and Scheduling

### predefined_hosts.CSIS_REQUEST_TIMER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

600

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Timers and Scheduling

### predefined_hosts.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers

### predefined_hosts.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.Event"
}

**Additional Topics:** Events and Handlers

### predefined_hosts.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### predefined_hosts.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.EventManager"
}

**Additional Topics:** Events and Handlers

### predefined_hosts.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts.EventManager"
}

**Additional Topics:** Events and Handlers

### predefined_hosts.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.EventManager"
}

**Additional Topics:** Events and Handlers

### predefined_hosts.HOST_AVAILABILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### predefined_hosts.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### predefined_hosts.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### predefined_hosts.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### predefined_hosts.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### predefined_hosts.PING_STATUSES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "NORM", 
    "REQUESTED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.PingData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PingData(value, status)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "status", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### predefined_hosts.PingData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.PingData"
}

### predefined_hosts.PingData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PingData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.PingData"
}

### predefined_hosts.PingData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PingData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts.PingData"
}

### predefined_hosts.PingData.status

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts.PingData"
}

### predefined_hosts.PingData.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts.PingData"
}

### predefined_hosts.REQUEST_RATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALWAYS", 
    "NEVER", 
    "ON_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts.UNDEFINED_PING_VAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### predefined_hosts._CSISRequestWorker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_makeUrl", 
    "run"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._CSISRequestWorker._makeUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._CSISRequestWorker"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._CSISRequestWorker.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._CSISRequestWorker"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._CSISResponseParser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (out, requestedIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### predefined_hosts._DEFAULT_PING_DATA

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "value", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "status", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "predefined_hosts.PingData"
}

### predefined_hosts._DEFINED_PING_VAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### predefined_hosts._HostItem

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HostItem(name, shortName, url, urlToken, urlIterator, keyPath, areaID, peripheryID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaID", 
    "keyPath", 
    "name", 
    "peripheryID", 
    "shortName", 
    "url", 
    "urlIterator", 
    "urlToken"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** File System and Packages

### predefined_hosts._HostItem._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HostItem object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HostItem object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.keyPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

**Additional Topics:** File System and Packages

### predefined_hosts._HostItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.shortName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.url

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.urlIterator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.urlToken

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._LOW_PING_BOUNDARY_VAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

59

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### predefined_hosts._LoginAppUrlIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "end", 
    "nextUrl", 
    "resume", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### predefined_hosts._LoginAppUrlIterator.end

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._LoginAppUrlIterator"
}

### predefined_hosts._LoginAppUrlIterator.nextUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._LoginAppUrlIterator"
}

### predefined_hosts._LoginAppUrlIterator.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._LoginAppUrlIterator"
}

### predefined_hosts._LoginAppUrlIterator.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._LoginAppUrlIterator"
}

### predefined_hosts._NORM_PING_BOUNDARY_VAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

119

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### predefined_hosts._PING_COOLDOWN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

600

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### predefined_hosts._PING_FORCE_COOLDOWN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### predefined_hosts._PingRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_PingRequester__pingCallback", 
    "_PingRequester__updatePing", 
    "clear", 
    "fini", 
    "request", 
    "result"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._PingRequester._PingRequester__pingCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PingRequester"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Missions and Objectives

### predefined_hosts._PingRequester._PingRequester__updatePing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PingRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._PingRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PingRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._PingRequester.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PingRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._PingRequester.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PingRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._PingRequester.result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PingRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._PreDefinedHostList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_PreDefinedHostList__autoLoginQueryCompleted", 
    "_PreDefinedHostList__choiceFromRecommended", 
    "_PreDefinedHostList__cleanCsisTimerCallback", 
    "_PreDefinedHostList__filterRecommendedByPing", 
    "_PreDefinedHostList__finishCsisQuery", 
    "_PreDefinedHostList__onCsisTimer", 
    "_PreDefinedHostList__onPingPerformed", 
    "_PreDefinedHostList__receiveAutoLoginCSISResponse", 
    "_PreDefinedHostList__receiveCsisResponse", 
    "_PreDefinedHostList__sendCsisQuery", 
    "_PreDefinedHostList__startCsisTimer", 
    "_determineRecommendHost", 
    "_makeHostItem", 
    "autoLoginQuery", 
    "byName", 
    "byUrl", 
    "fini", 
    "first", 
    "getDefaultCSISStatus", 
    "getHostPingData", 
    "getPingResult", 
    "getSimpleHostsList", 
    "hosts", 
    "hostsWithRoaming", 
    "isRoamingPeriphery", 
    "lastRoamingHosts", 
    "peripheries", 
    "periphery", 
    "predefined", 
    "readScriptConfig", 
    "requestPing", 
    "resetQueryResult", 
    "roaming", 
    "roamingHosts", 
    "setAvailablePeripheriesByRoutingGroup", 
    "shortList", 
    "startCSISUpdate", 
    "stopCSISUpdate", 
    "urlIterator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__autoLoginQueryCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__choiceFromRecommended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__cleanCsisTimerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__filterRecommendedByPing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recommended)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__finishCsisQuery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__onCsisTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Timers and Scheduling

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__onPingPerformed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__receiveAutoLoginCSISResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Client-Server Communication

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__receiveCsisResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Client-Server Communication

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__sendCsisQuery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__startCsisTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Timers and Scheduling

### predefined_hosts._PreDefinedHostList._determineRecommendHost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList._makeHostItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.autoLoginQuery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.byName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.byUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.first

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.getDefaultCSISStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.getHostPingData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.getPingResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.getSimpleHostsList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.hosts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.hostsWithRoaming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.isRoamingPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.lastRoamingHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.peripheries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.periphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.predefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.readScriptConfig

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Resources and Configuration

### predefined_hosts._PreDefinedHostList.requestPing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### predefined_hosts._PreDefinedHostList.resetQueryResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.roaming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.roamingHosts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.setAvailablePeripheriesByRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, availablePeripheries)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.shortList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.startCSISUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.stopCSISUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.urlIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, primary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._createDefaultCSISResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestedIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### predefined_hosts._getCSISWorker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (csisUrl, receiveCsisResponse, peripheries)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### predefined_hosts._getPingStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pingVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### predefined_hosts._isReplay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (opType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Replays and Battle Recording

### predefined_hosts.g_preDefinedHosts

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts.getHostURL

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### predefined_hosts.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### predefined_hosts.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- predefined_hosts.PING_STATUSES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- predefined_hosts - **IMPORTS** -> future.moves.urllib.request (Runtime module namespace reference)
- predefined_hosts - **IMPORTS** -> random (Runtime module namespace reference)
- predefined_hosts - **IMPORTS** -> future.moves.urllib.parse (Runtime module namespace reference)
- predefined_hosts.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.remove (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.add (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.isBitSet (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.removeIfHas (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.addIfNot (Runtime class dictionary)
- predefined_hosts.BitmaskHelper - **DECLARES_METHOD** -> predefined_hosts.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- predefined_hosts - **IMPORTS** -> operator (Runtime module namespace reference)
- predefined_hosts - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts.PingData (Instance found in module global namespace)
- predefined_hosts.AUTO_LOGIN_QUERY_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- predefined_hosts.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- predefined_hosts.EventManager - **DECLARES_PROPERTY** -> predefined_hosts.EventManager.hasAnyListener (Runtime property descriptor)
- predefined_hosts.EventManager - **DECLARES_METHOD** -> predefined_hosts.EventManager.clear (Runtime class dictionary)
- predefined_hosts.EventManager - **DECLARES_METHOD** -> predefined_hosts.EventManager.register (Runtime class dictionary)
- predefined_hosts.HOST_AVAILABILITY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- predefined_hosts.REQUEST_RATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- predefined_hosts._CSISRequestWorker - **INHERITS** -> threading.Thread (Runtime class __bases__)
- predefined_hosts._CSISRequestWorker - **DECLARES_METHOD** -> predefined_hosts._CSISRequestWorker.run (Runtime class dictionary)
- predefined_hosts._CSISRequestWorker - **DECLARES_METHOD** -> predefined_hosts._CSISRequestWorker._makeUrl (Runtime class dictionary)
- predefined_hosts - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- predefined_hosts._PingRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- predefined_hosts._PingRequester - **DECLARES_METHOD** -> predefined_hosts._PingRequester.clear (Runtime class dictionary)
- predefined_hosts._PingRequester - **DECLARES_METHOD** -> predefined_hosts._PingRequester.request (Runtime class dictionary)
- predefined_hosts._PingRequester - **DECLARES_METHOD** -> predefined_hosts._PingRequester.fini (Runtime class dictionary)
- predefined_hosts._PingRequester - **DECLARES_METHOD** -> predefined_hosts._PingRequester._PingRequester__pingCallback (Runtime class dictionary)
- predefined_hosts._PingRequester - **DECLARES_METHOD** -> predefined_hosts._PingRequester.result (Runtime class dictionary)
- predefined_hosts._PingRequester - **DECLARES_METHOD** -> predefined_hosts._PingRequester._PingRequester__updatePing (Runtime class dictionary)
- predefined_hosts._LoginAppUrlIterator - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- predefined_hosts._LoginAppUrlIterator - **DECLARES_METHOD** -> predefined_hosts._LoginAppUrlIterator.nextUrl (Runtime class dictionary)
- predefined_hosts._LoginAppUrlIterator - **DECLARES_METHOD** -> predefined_hosts._LoginAppUrlIterator.suspend (Runtime class dictionary)
- predefined_hosts._LoginAppUrlIterator - **DECLARES_METHOD** -> predefined_hosts._LoginAppUrlIterator.end (Runtime class dictionary)
- predefined_hosts._LoginAppUrlIterator - **DECLARES_METHOD** -> predefined_hosts._LoginAppUrlIterator.resume (Runtime class dictionary)
- predefined_hosts._HostItem - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- predefined_hosts._HostItem - **DECLARES_PROPERTY** -> predefined_hosts._HostItem.urlIterator (Runtime property descriptor)
- predefined_hosts._HostItem - **DECLARES_METHOD** -> predefined_hosts._HostItem._make (Runtime class dictionary)
- predefined_hosts._HostItem - **DECLARES_METHOD** -> predefined_hosts._HostItem._replace (Runtime class dictionary)
- predefined_hosts._HostItem - **DECLARES_METHOD** -> predefined_hosts._HostItem._asdict (Runtime class dictionary)
- predefined_hosts._HostItem - **DECLARES_PROPERTY** -> predefined_hosts._HostItem.shortName (Runtime property descriptor)
- predefined_hosts._HostItem - **DECLARES_PROPERTY** -> predefined_hosts._HostItem.areaID (Runtime property descriptor)
- predefined_hosts._HostItem - **DECLARES_PROPERTY** -> predefined_hosts._HostItem.name (Runtime property descriptor)
- predefined_hosts._HostItem - **DECLARES_PROPERTY** -> predefined_hosts._HostItem.url (Runtime property descriptor)
- predefined_hosts._HostItem - **DECLARES_PROPERTY** -> predefined_hosts._HostItem.peripheryID (Runtime property descriptor)
- predefined_hosts._HostItem - **DECLARES_PROPERTY** -> predefined_hosts._HostItem.urlToken (Runtime property descriptor)
- predefined_hosts._HostItem - **DECLARES_PROPERTY** -> predefined_hosts._HostItem.keyPath (Runtime property descriptor)
- predefined_hosts.CSIS_ACTION - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- predefined_hosts - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- predefined_hosts - **IMPORTS** -> constants (Runtime module namespace reference)
- predefined_hosts - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- predefined_hosts.PingData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- predefined_hosts.PingData - **DECLARES_PROPERTY** -> predefined_hosts.PingData.status (Runtime property descriptor)
- predefined_hosts.PingData - **DECLARES_METHOD** -> predefined_hosts.PingData._make (Runtime class dictionary)
- predefined_hosts.PingData - **DECLARES_PROPERTY** -> predefined_hosts.PingData.value (Runtime property descriptor)
- predefined_hosts.PingData - **DECLARES_METHOD** -> predefined_hosts.PingData._replace (Runtime class dictionary)
- predefined_hosts.PingData - **DECLARES_METHOD** -> predefined_hosts.PingData._asdict (Runtime class dictionary)
- predefined_hosts - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- predefined_hosts - **IMPORTS** -> threading (Runtime module namespace reference)
- predefined_hosts - **IMPORTS** -> time (Runtime module namespace reference)
- predefined_hosts._PreDefinedHostList - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__onPingPerformed (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.getHostPingData (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__receiveCsisResponse (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.resetQueryResult (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__choiceFromRecommended (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.peripheries (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.isRoamingPeriphery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.stopCSISUpdate (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.predefined (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.setAvailablePeripheriesByRoutingGroup (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__filterRecommendedByPing (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.autoLoginQuery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.getSimpleHostsList (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.roamingHosts (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_PROPERTY** -> predefined_hosts._PreDefinedHostList.lastRoamingHosts (Runtime property descriptor)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.periphery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.hostsWithRoaming (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__cleanCsisTimerCallback (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.readScriptConfig (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.urlIterator (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.getDefaultCSISStatus (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.byName (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__receiveAutoLoginCSISResponse (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.requestPing (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.shortList (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.byUrl (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.roaming (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__startCsisTimer (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.fini (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__finishCsisQuery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._makeHostItem (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__onCsisTimer (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.getPingResult (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__sendCsisQuery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.startCSISUpdate (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.hosts (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._determineRecommendHost (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList._PreDefinedHostList__autoLoginQueryCompleted (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList - **DECLARES_METHOD** -> predefined_hosts._PreDefinedHostList.first (Runtime class dictionary)
- predefined_hosts.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- predefined_hosts.Event - **DECLARES_METHOD** -> predefined_hosts.Event.clear (Runtime class dictionary)