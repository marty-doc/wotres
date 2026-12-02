# account_helpers.optional_devices_assistant_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.optional_devices_assistant_config
- **Objects:** 79
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.optional_devices_assistant_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/optional_devices_assistant_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "DEFAULT_ROLE", 
    "EQUIPMENT_NAME_TO_GENERIC_OPTIONAL_DEVICE_MAP", 
    "ROLE_LABEL_TO_TYPE", 
    "ResMgr", 
    "SoftException", 
    "StringIO", 
    "VEHICLE_CLASS_INDICES", 
    "VehicleLevelClassRoleGroup", 
    "VehicleLoadout", 
    "_FALLBACK_CONFIG_FILE", 
    "_USAGE_CONFIG_FILE", 
    "_USAGE_CONFIG_FILE_LEGENDARY", 
    "_getVehicleTypeCompDescr", 
    "_readOptionalDevicesFallbackUsage", 
    "absolute_import", 
    "csv", 
    "readOptionalDevicesUsageConfig", 
    "readOptionalDevicesUsageFallbackConfig", 
    "typing", 
    "unicode"
  ]
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.DEFAULT_ROLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

NotDefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.SoftException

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

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Text I/O implementation using an in-memory buffer.

The initial_value argument sets the value of object.  The newline
argument is like the one of TextIOWrapper's constructor.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "close", 
    "closed", 
    "getvalue", 
    "line_buffering", 
    "newlines", 
    "next", 
    "read", 
    "readable", 
    "readline", 
    "seek", 
    "seekable", 
    "tell", 
    "truncate", 
    "writable", 
    "write"
  ], 
  "bases": [
    "_io._TextIOBase"
  ]
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.close

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Close the IO object. Attempting any further operation after the
object is closed will raise a ValueError.

This method has no effect if the file is already closed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Visual Effects, Missions and Objectives, Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.getvalue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Retrieve the entire contents of the object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Read at most n characters, returned as a string.

If the argument is negative or omitted, read until EOF
is reached. Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.readable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readable() -> bool. Returns True if the IO object can be read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.readline

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Read until newline or EOF.

Returns an empty string if EOF is hit immediately.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Damage and Destruction, Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.seek

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Change stream position.

Seek to character offset pos relative to position indicated by whence:
    0  Start of stream (the default).  pos should be >= 0;
    1  Current position - pos must be 0;
    2  End of stream - pos must be 0.
Returns the new absolute position.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.seekable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

seekable() -> bool. Returns True if the IO object can be seeked.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.tell

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Tell the current file position.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Truncate size to pos.

The pos argument defaults to the current file position, as
returned by tell().  The current file position is unchanged.
Returns the new absolute position.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.writable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writable() -> bool. Returns True if the IO object can be written.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.StringIO.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Write string to file.

Returns the number of characters written, which is always equal to
the length of the string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.StringIO"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleLevelClassRoleGroup(level, vehClass, role)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "role", 
    "vehClass"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleLevelClassRoleGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleLevelClassRoleGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.role

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.vehClass

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLoadout

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleLoadout(devices, percentage)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "devices", 
    "percentage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLoadout._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLoadout._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleLoadout object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLoadout._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleLoadout object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLoadout.devices

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config.VehicleLoadout.percentage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.optional_devices_assistant_config.VehicleLoadout"
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config._FALLBACK_CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/optional_devices_assistance/optional_devices_fallback_usage.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config._USAGE_CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/optional_devices_assistance/optional_devices_usage.csv

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config._USAGE_CONFIG_FILE_LEGENDARY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/optional_devices_assistance/optional_devices_usage_legendary.csv

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### account_helpers.optional_devices_assistant_config._getVehicleTypeCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

### account_helpers.optional_devices_assistant_config._readOptionalDevicesFallbackUsage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.optional_devices_assistant_config.readOptionalDevicesUsageConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fileName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.optional_devices_assistant_config.readOptionalDevicesUsageFallbackConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.optional_devices_assistant_config.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### account_helpers.optional_devices_assistant_config.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.optional_devices_assistant_config.unicode"
}

**Additional Topics:** Localization and Text, Resources and Configuration

## Relationships

- account_helpers.optional_devices_assistant_config.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.upper (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.isnumeric (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.startswith (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.lstrip (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.rpartition (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.replace (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.isdigit (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.endswith (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.splitlines (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.expandtabs (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.strip (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.ljust (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.isdecimal (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.rjust (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.isalnum (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.rindex (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.capitalize (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.format (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.find (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.decode (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.isalpha (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.split (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.rstrip (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode._formatter_parser (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.translate (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.istitle (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.index (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.swapcase (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.islower (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.zfill (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.rsplit (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.encode (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.count (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.lower (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.join (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.center (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.partition (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.rfind (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.isspace (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode._formatter_field_name_split (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.title (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.unicode - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.unicode.isupper (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup - **DECLARES_PROPERTY** -> account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.vehClass (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup - **DECLARES_PROPERTY** -> account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.level (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._make (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._replace (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup._asdict (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup - **DECLARES_PROPERTY** -> account_helpers.optional_devices_assistant_config.VehicleLevelClassRoleGroup.role (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config.StringIO - **INHERITS** -> _io._TextIOBase (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.writable (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.truncate (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.read (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.readable (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.next (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.write (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.seekable (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.close (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.readline (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.getvalue (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.seek (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.StringIO - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.StringIO.tell (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- account_helpers.optional_devices_assistant_config.VehicleLoadout - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- account_helpers.optional_devices_assistant_config.VehicleLoadout - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.VehicleLoadout._make (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLoadout - **DECLARES_PROPERTY** -> account_helpers.optional_devices_assistant_config.VehicleLoadout.devices (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config.VehicleLoadout - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.VehicleLoadout._replace (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLoadout - **DECLARES_METHOD** -> account_helpers.optional_devices_assistant_config.VehicleLoadout._asdict (Runtime class dictionary)
- account_helpers.optional_devices_assistant_config.VehicleLoadout - **DECLARES_PROPERTY** -> account_helpers.optional_devices_assistant_config.VehicleLoadout.percentage (Runtime property descriptor)
- account_helpers.optional_devices_assistant_config - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.optional_devices_assistant_config - **IMPORTS** -> csv (Runtime module namespace reference)