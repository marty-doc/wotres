# shared_utils.avatar_helpers.VehicleTelemetry

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/shared_utils.avatar_helpers.VehicleTelemetry
- **Objects:** 24
- **Updated:** 2026-12-02 11:22:44

## Objects

### shared_utils.avatar_helpers.VehicleTelemetry

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ENABLE_DEBUG_DYNAMICS_INFO", 
    "G", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ResMgr", 
    "UnicodeFileAdapter", 
    "VehicleTelemetry", 
    "absolute_import", 
    "datetime", 
    "division", 
    "math", 
    "open", 
    "os", 
    "pickle", 
    "print_function", 
    "viewitems", 
    "zlib"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.ENABLE_DEBUG_DYNAMICS_INFO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.G

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9.81

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.LOG_CODEPOINT_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "write", 
    "writelines"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter.writelines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lines)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DYNAMICS_LOG_DIR", 
    "HEADER_TEMPLATE", 
    "LOG_LINE_TEMPLATE", 
    "NAME_DELIMITER", 
    "_VehicleTelemetry__checkDynLogDir", 
    "_VehicleTelemetry__closeDynamicsLog", 
    "_VehicleTelemetry__generateDynamicsLogName", 
    "_VehicleTelemetry__logDynamics", 
    "_VehicleTelemetry__onStop", 
    "_VehicleTelemetry__openDynamicsLog", 
    "_VehicleTelemetry__writeHeader", 
    "enableVehiclePhysicsTelemetry", 
    "isSimulationComplete", 
    "physicsDebugInfo", 
    "receivePhysicsDebugInfo", 
    "recordVehicleDynamics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__checkDynLogDir

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__closeDynamicsLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__generateDynamicsLogName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__logDynamics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramNamesMap, snapshots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__onStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__openDynamicsLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, refTime, refDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__writeHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.enableVehiclePhysicsTelemetry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.isSimulationComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.physicsDebugInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.receivePhysicsDebugInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, modifDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.recordVehicleDynamics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### shared_utils.avatar_helpers.VehicleTelemetry.open

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Open file and return a stream.  Raise IOError upon failure.

file is either a text or byte string giving the name (and the path
if the file isn't in the current working directory) of the file to
be opened or an integer file descriptor of the file to be
wrapped. (If a file descriptor is given, it is closed when the
returned I/O object is closed, unless closefd is set to False.)

mode is an optional string that specifies the mode in which the file
is opened. It defaults to 'r' which means open for reading in text
mode.  Other common values are 'w' for writing (truncating the file if
it already exists), and 'a' for appending (which on some Unix systems,
means that all writes append to the end of the file regardless of the
current seek position). In text mode, if encoding is not specified the
encoding used is platform dependent. (For reading and writing raw
bytes use binary mode and leave encoding unspecified.) The available
modes are:

========= ===============================================================
Character Meaning
--------- ---------------------------------------------------------------
'r'       open for reading (default)
'w'       open for writing, truncating the file first
'a'       open for writing, appending to the end of the file if it exists
'b'       binary mode
't'       text mode (default)
'+'       open a disk file for updating (reading and writing)
'U'       universal newline mode (for backwards compatibility; unneeded
          for new code)
========= ===============================================================

The default mode is 'rt' (open for reading text). For binary random
access, the mode 'w+b' opens and truncates the file to 0 bytes, while
'r+b' opens the file without truncation.

Python distinguishes between files opened in binary and text modes,
even when the underlying operating system doesn't. Files opened in
binary mode (appending 'b' to the mode argument) return contents as
bytes objects without any decoding. In text mode (the

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Platform and System Integration, Battle Modes and Scenarios, Entities and Components

### shared_utils.avatar_helpers.VehicleTelemetry.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter.write (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter.writelines (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry - **IMPORTS** -> os (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry - **IMPORTS** -> zlib (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry - **IMPORTS** -> datetime (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry - **IMPORTS** -> math (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__closeDynamicsLog (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__logDynamics (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__onStop (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.enableVehiclePhysicsTelemetry (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_PROPERTY** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.physicsDebugInfo (Runtime property descriptor)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.recordVehicleDynamics (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.isSimulationComplete (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__writeHeader (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__generateDynamicsLogName (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.receivePhysicsDebugInfo (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__openDynamicsLog (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry - **DECLARES_METHOD** -> shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__checkDynLogDir (Runtime class dictionary)