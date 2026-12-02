# dict2model.fields

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/dict2model.fields
- **Objects:** 90
- **Updated:** 2026-12-02 10:58:50

## Objects

### dict2model.fields

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dict2model/fields.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "AccessDeniedField", 
    "AccessToFieldDeniedError", 
    "Boolean", 
    "DateTime", 
    "Dict", 
    "Field", 
    "Float", 
    "HexColorCode", 
    "IntEnum", 
    "Integer", 
    "List", 
    "ListFromString", 
    "Math", 
    "Nested", 
    "NonEmptyString", 
    "Number", 
    "SoftException", 
    "StrEnum", 
    "StrictEnum", 
    "String", 
    "UniCapList", 
    "Url", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "absolute_import", 
    "datetime", 
    "enum", 
    "typing", 
    "utils", 
    "validate", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.AccessDeniedField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.AccessToFieldDeniedError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Boolean

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_falseValues", 
    "_serialize", 
    "_trueValues"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Boolean._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Boolean"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Boolean._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Boolean"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Boolean._serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Boolean"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.DateTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_deserialize", 
    "_localtime", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.DateTime._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.DateTime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.DateTime._serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.DateTime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_keyFieldOrSchema", 
    "_serialize", 
    "_valueFieldOrSchema"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Dict._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, skipValidation, keyConverter, valueConverter, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Dict"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Dict._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Dict"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Dict._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Dict"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_deserialize", 
    "_deserializedValidators", 
    "_serialize", 
    "_serializedValidators", 
    "default", 
    "deserialize", 
    "filterParams", 
    "required", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Field._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Field"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Field._serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Field"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Field.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Field"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Field.serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Field"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Float

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "numberType"
  ], 
  "bases": [
    "dict2model.fields.Number"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Float.numberType

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

float(x) -> floating point number

Convert a string or number to a floating point number, if possible.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Float"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.HexColorCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COLOR_CODE_RE"
  ], 
  "bases": [
    "dict2model.fields.String"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "dict2model.fields.StrictEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.IntEnum._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.IntEnum"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Integer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "numberType"
  ], 
  "bases": [
    "dict2model.fields.Number"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Integer.numberType

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Integer"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### dict2model.fields.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_fieldOrSchema", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.List._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, skipValidation, converter, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.List"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.List._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.List"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.List._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.List"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.ListFromString

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_delimiter", 
    "_deserialize", 
    "_listOfFields", 
    "_serialize", 
    "_splitString", 
    "_stringField"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.ListFromString._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.ListFromString"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.ListFromString._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.ListFromString"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.ListFromString._splitString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, string)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.ListFromString"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Nested

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_deserialize", 
    "_schema", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Nested._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Nested"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Nested._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Nested"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.NonEmptyString

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "dict2model.fields.String"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Number

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_serialize", 
    "_serializeAsString", 
    "_toString", 
    "numberType", 
    "serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Number._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Number"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Number._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Number"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Number._serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Number"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Number._toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Number"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Number.numberType

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

float(x) -> floating point number

Convert a string or number to a floating point number, if possible.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Number"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Number.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Number"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### dict2model.fields.StrEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "dict2model.fields.StrictEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.StrEnum._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.StrEnum"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.StrictEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_enumClass", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.StrictEnum._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.StrictEnum"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.StrictEnum._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.StrictEnum"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.StrictEnum._serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.StrictEnum"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.String

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.String._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.String"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.String._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.String"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.String._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.String"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.UniCapList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "dict2model.fields.List"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.UniCapList._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, skipValidation, converter, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.UniCapList"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Url

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_relative"
  ], 
  "bases": [
    "dict2model.fields.String"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.ValidationError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.fields.ValidationErrorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_data", 
    "_indicator", 
    "_str", 
    "data"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.fields.ValidationErrorMessage.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.fields.ValidationErrorMessage"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.fields.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_serialize", 
    "_vectorClass", 
    "_zeroVector", 
    "deserialize"
  ], 
  "bases": [
    "dict2model.fields.ListFromString"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Vector2._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Vector2"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Vector2._vectorClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Vector2"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Vector2.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Vector2"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_vectorClass", 
    "_zeroVector"
  ], 
  "bases": [
    "dict2model.fields.Vector2"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Vector3._vectorClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Vector3"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Vector4

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_vectorClass", 
    "_zeroVector"
  ], 
  "bases": [
    "dict2model.fields.Vector2"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.Vector4._vectorClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### dict2model.fields.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### dict2model.fields.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.fields.datetime"
}

**Additional Topics:** Equipment and Consumables

### dict2model.fields.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- dict2model.fields.AccessDeniedField - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.fields.HexColorCode - **INHERITS** -> dict2model.fields.String (Runtime class __bases__)
- dict2model.fields.ListFromString - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.ListFromString - **DECLARES_METHOD** -> dict2model.fields.ListFromString._deserialize (Runtime class dictionary)
- dict2model.fields.ListFromString - **DECLARES_METHOD** -> dict2model.fields.ListFromString._splitString (Runtime class dictionary)
- dict2model.fields.ListFromString - **DECLARES_METHOD** -> dict2model.fields.ListFromString._serialize (Runtime class dictionary)
- dict2model.fields.ValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- dict2model.fields.Url - **INHERITS** -> dict2model.fields.String (Runtime class __bases__)
- dict2model.fields.Vector4 - **INHERITS** -> dict2model.fields.Vector2 (Runtime class __bases__)
- dict2model.fields.Vector4 - **DECLARES_METHOD** -> dict2model.fields.Vector4._vectorClass (Runtime class dictionary)
- dict2model.fields - **IMPORTS** -> dict2model.utils (Runtime module namespace reference)
- dict2model.fields - **IMPORTS** -> enum (Runtime module namespace reference)
- dict2model.fields.List - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.List - **DECLARES_METHOD** -> dict2model.fields.List._deserialize (Runtime class dictionary)
- dict2model.fields.List - **DECLARES_METHOD** -> dict2model.fields.List._convert (Runtime class dictionary)
- dict2model.fields.List - **DECLARES_METHOD** -> dict2model.fields.List._serialize (Runtime class dictionary)
- dict2model.fields.NonEmptyString - **INHERITS** -> dict2model.fields.String (Runtime class __bases__)
- dict2model.fields.DateTime - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.DateTime - **DECLARES_METHOD** -> dict2model.fields.DateTime._deserialize (Runtime class dictionary)
- dict2model.fields.DateTime - **DECLARES_METHOD** -> dict2model.fields.DateTime._serialize (Runtime class dictionary)
- dict2model.fields.ValidationErrorMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.fields.ValidationErrorMessage - **DECLARES_PROPERTY** -> dict2model.fields.ValidationErrorMessage.data (Runtime property descriptor)
- dict2model.fields.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.fields.Field - **DECLARES_METHOD** -> dict2model.fields.Field.serialize (Runtime class dictionary)
- dict2model.fields.Field - **DECLARES_METHOD** -> dict2model.fields.Field.deserialize (Runtime class dictionary)
- dict2model.fields.Field - **DECLARES_METHOD** -> dict2model.fields.Field._deserialize (Runtime class dictionary)
- dict2model.fields.Field - **DECLARES_METHOD** -> dict2model.fields.Field._serialize (Runtime class dictionary)
- dict2model.fields.Vector3 - **INHERITS** -> dict2model.fields.Vector2 (Runtime class __bases__)
- dict2model.fields.Vector3 - **DECLARES_METHOD** -> dict2model.fields.Vector3._vectorClass (Runtime class dictionary)
- dict2model.fields.IntEnum - **INHERITS** -> dict2model.fields.StrictEnum (Runtime class __bases__)
- dict2model.fields.IntEnum - **DECLARES_METHOD** -> dict2model.fields.IntEnum._convert (Runtime class dictionary)
- dict2model.fields.Nested - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.Nested - **DECLARES_METHOD** -> dict2model.fields.Nested._deserialize (Runtime class dictionary)
- dict2model.fields.Nested - **DECLARES_METHOD** -> dict2model.fields.Nested._serialize (Runtime class dictionary)
- dict2model.fields - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- dict2model.fields.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.isoformat (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.ctime (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.replace (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.utctimetuple (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.utcoffset (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.utcnow (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.date (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.now (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.dst (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.astimezone (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.strptime (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.fromtimestamp (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.utcfromtimestamp (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.combine (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.timetuple (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.time (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.timetz (Runtime class dictionary)
- dict2model.fields.datetime - **DECLARES_METHOD** -> dict2model.fields.datetime.tzname (Runtime class dictionary)
- dict2model.fields.UniCapList - **INHERITS** -> dict2model.fields.List (Runtime class __bases__)
- dict2model.fields.UniCapList - **DECLARES_METHOD** -> dict2model.fields.UniCapList._convert (Runtime class dictionary)
- dict2model.fields.StrictEnum - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.StrictEnum - **DECLARES_METHOD** -> dict2model.fields.StrictEnum._deserialize (Runtime class dictionary)
- dict2model.fields.StrictEnum - **DECLARES_METHOD** -> dict2model.fields.StrictEnum._convert (Runtime class dictionary)
- dict2model.fields.StrictEnum - **DECLARES_METHOD** -> dict2model.fields.StrictEnum._serialize (Runtime class dictionary)
- dict2model.fields.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- dict2model.fields.AccessToFieldDeniedError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- dict2model.fields.String - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.String - **DECLARES_METHOD** -> dict2model.fields.String._deserialize (Runtime class dictionary)
- dict2model.fields.String - **DECLARES_METHOD** -> dict2model.fields.String._convert (Runtime class dictionary)
- dict2model.fields.String - **DECLARES_METHOD** -> dict2model.fields.String._serialize (Runtime class dictionary)
- dict2model.fields.Float - **INHERITS** -> dict2model.fields.Number (Runtime class __bases__)
- dict2model.fields.Float - **DECLARES_METHOD** -> dict2model.fields.Float.numberType (Runtime class dictionary)
- dict2model.fields.Number - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.Number - **DECLARES_METHOD** -> dict2model.fields.Number.numberType (Runtime class dictionary)
- dict2model.fields.Number - **DECLARES_METHOD** -> dict2model.fields.Number.serialize (Runtime class dictionary)
- dict2model.fields.Number - **DECLARES_METHOD** -> dict2model.fields.Number._deserialize (Runtime class dictionary)
- dict2model.fields.Number - **DECLARES_METHOD** -> dict2model.fields.Number._toString (Runtime class dictionary)
- dict2model.fields.Number - **DECLARES_METHOD** -> dict2model.fields.Number._convert (Runtime class dictionary)
- dict2model.fields.Number - **DECLARES_METHOD** -> dict2model.fields.Number._serialize (Runtime class dictionary)
- dict2model.fields.Dict - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.Dict - **DECLARES_METHOD** -> dict2model.fields.Dict._deserialize (Runtime class dictionary)
- dict2model.fields.Dict - **DECLARES_METHOD** -> dict2model.fields.Dict._convert (Runtime class dictionary)
- dict2model.fields.Dict - **DECLARES_METHOD** -> dict2model.fields.Dict._serialize (Runtime class dictionary)
- dict2model.fields.Boolean - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- dict2model.fields.Boolean - **DECLARES_METHOD** -> dict2model.fields.Boolean._deserialize (Runtime class dictionary)
- dict2model.fields.Boolean - **DECLARES_METHOD** -> dict2model.fields.Boolean._convert (Runtime class dictionary)
- dict2model.fields.Boolean - **DECLARES_METHOD** -> dict2model.fields.Boolean._serialize (Runtime class dictionary)
- dict2model.fields - **IMPORTS** -> Math (Runtime module namespace reference)
- dict2model.fields - **IMPORTS** -> typing (Runtime module namespace reference)
- dict2model.fields.Integer - **INHERITS** -> dict2model.fields.Number (Runtime class __bases__)
- dict2model.fields.Integer - **DECLARES_METHOD** -> dict2model.fields.Integer.numberType (Runtime class dictionary)
- dict2model.fields.Vector2 - **INHERITS** -> dict2model.fields.ListFromString (Runtime class __bases__)
- dict2model.fields.Vector2 - **DECLARES_METHOD** -> dict2model.fields.Vector2.deserialize (Runtime class dictionary)
- dict2model.fields.Vector2 - **DECLARES_METHOD** -> dict2model.fields.Vector2._serialize (Runtime class dictionary)
- dict2model.fields.Vector2 - **DECLARES_METHOD** -> dict2model.fields.Vector2._vectorClass (Runtime class dictionary)
- dict2model.fields.StrEnum - **INHERITS** -> dict2model.fields.StrictEnum (Runtime class __bases__)
- dict2model.fields.StrEnum - **DECLARES_METHOD** -> dict2model.fields.StrEnum._convert (Runtime class dictionary)