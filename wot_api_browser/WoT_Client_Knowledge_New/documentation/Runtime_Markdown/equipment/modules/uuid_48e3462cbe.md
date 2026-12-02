# uuid

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uuid
- **Objects:** 60
- **Updated:** 2026-12-02 11:23:17

## Objects

### uuid

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/uuid.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "NAMESPACE_DNS", 
    "NAMESPACE_OID", 
    "NAMESPACE_URL", 
    "NAMESPACE_X500", 
    "RESERVED_FUTURE", 
    "RESERVED_MICROSOFT", 
    "RESERVED_NCS", 
    "RFC_4122", 
    "UUID", 
    "_NODE_GETTERS_UNIX", 
    "_NODE_GETTERS_WIN32", 
    "_UuidCreate", 
    "_arp_getnode", 
    "_find_mac", 
    "_ifconfig_getnode", 
    "_ipconfig_getnode", 
    "_lanscan_getnode", 
    "_last_timestamp", 
    "_netbios_getnode", 
    "_netstat_getnode", 
    "_node", 
    "_popen", 
    "_random_getnode", 
    "_unixdll_getnode", 
    "_uuid_generate_time", 
    "_windll_getnode", 
    "getnode", 
    "os", 
    "uuid1", 
    "uuid3", 
    "uuid4", 
    "uuid5"
  ]
}

### uuid.NAMESPACE_DNS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "int", 
      "type": "__builtin__.long"
    }
  ], 
  "class": "uuid.UUID"
}

### uuid.NAMESPACE_OID

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "int", 
      "type": "__builtin__.long"
    }
  ], 
  "class": "uuid.UUID"
}

### uuid.NAMESPACE_URL

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "int", 
      "type": "__builtin__.long"
    }
  ], 
  "class": "uuid.UUID"
}

### uuid.NAMESPACE_X500

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "int", 
      "type": "__builtin__.long"
    }
  ], 
  "class": "uuid.UUID"
}

### uuid.RESERVED_FUTURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reserved for future definition

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### uuid.RESERVED_MICROSOFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reserved for Microsoft compatibility

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### uuid.RESERVED_NCS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reserved for NCS compatibility

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### uuid.RFC_4122

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

specified in RFC 4122

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### uuid.UUID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "bytes", 
    "bytes_le", 
    "clock_seq", 
    "clock_seq_hi_variant", 
    "clock_seq_low", 
    "fields", 
    "get_bytes", 
    "get_bytes_le", 
    "get_clock_seq", 
    "get_clock_seq_hi_variant", 
    "get_clock_seq_low", 
    "get_fields", 
    "get_hex", 
    "get_node", 
    "get_time", 
    "get_time_hi_version", 
    "get_time_low", 
    "get_time_mid", 
    "get_urn", 
    "get_variant", 
    "get_version", 
    "hex", 
    "node", 
    "time", 
    "time_hi_version", 
    "time_low", 
    "time_mid", 
    "urn", 
    "variant", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uuid.UUID.bytes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.bytes_le

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.clock_seq

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.clock_seq_hi_variant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.clock_seq_low

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.fields

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_bytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_bytes_le

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_clock_seq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_clock_seq_hi_variant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_clock_seq_low

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_fields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_hex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_node

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

**Additional Topics:** XML and Game Configuration

### uuid.UUID.get_time

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_time_hi_version

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_time_low

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_time_mid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_urn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_variant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.get_version

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uuid.UUID"
}

### uuid.UUID.hex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.node

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

**Additional Topics:** XML and Game Configuration

### uuid.UUID.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.time_hi_version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.time_low

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.time_mid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.urn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.variant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid.UUID.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uuid.UUID"
}

### uuid._UuidCreate

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### uuid._arp_getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### uuid._find_mac

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command, args, hw_identifiers, get_index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### uuid._ifconfig_getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### uuid._ipconfig_getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### uuid._lanscan_getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### uuid._last_timestamp

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### uuid._netbios_getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### uuid._netstat_getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### uuid._node

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** XML and Game Configuration

### uuid._popen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command, args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### uuid._random_getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### uuid._unixdll_getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### uuid._uuid_generate_time

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### uuid._windll_getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### uuid.getnode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### uuid.uuid1

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (node=, clock_seq=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### uuid.uuid3

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (namespace, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### uuid.uuid4

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### uuid.uuid5

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (namespace, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- uuid - **EXPOSES_RUNTIME_INSTANCE** -> uuid.UUID (Instance found in module global namespace)
- uuid - **EXPOSES_RUNTIME_INSTANCE** -> uuid.UUID (Instance found in module global namespace)
- uuid.UUID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.node (Runtime property descriptor)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_time_hi_version (Runtime class dictionary)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_time_mid (Runtime class dictionary)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_variant (Runtime class dictionary)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.clock_seq_hi_variant (Runtime property descriptor)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.time_hi_version (Runtime property descriptor)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_fields (Runtime class dictionary)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.hex (Runtime property descriptor)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.version (Runtime property descriptor)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_clock_seq (Runtime class dictionary)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_bytes (Runtime class dictionary)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_hex (Runtime class dictionary)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.clock_seq (Runtime property descriptor)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.time_low (Runtime property descriptor)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_time (Runtime class dictionary)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.variant (Runtime property descriptor)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.time_mid (Runtime property descriptor)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_bytes_le (Runtime class dictionary)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_clock_seq_low (Runtime class dictionary)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_clock_seq_hi_variant (Runtime class dictionary)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_node (Runtime class dictionary)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.fields (Runtime property descriptor)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.urn (Runtime property descriptor)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_urn (Runtime class dictionary)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.bytes (Runtime property descriptor)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.bytes_le (Runtime property descriptor)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.clock_seq_low (Runtime property descriptor)
- uuid.UUID - **DECLARES_PROPERTY** -> uuid.UUID.time (Runtime property descriptor)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_version (Runtime class dictionary)
- uuid.UUID - **DECLARES_METHOD** -> uuid.UUID.get_time_low (Runtime class dictionary)
- uuid - **EXPOSES_RUNTIME_INSTANCE** -> uuid.UUID (Instance found in module global namespace)
- uuid - **IMPORTS** -> os (Runtime module namespace reference)
- uuid - **EXPOSES_RUNTIME_INSTANCE** -> uuid.UUID (Instance found in module global namespace)