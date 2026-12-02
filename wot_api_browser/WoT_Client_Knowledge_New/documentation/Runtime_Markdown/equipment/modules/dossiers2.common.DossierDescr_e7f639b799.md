# dossiers2.common.DossierDescr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.common.DossierDescr
- **Objects:** 40
- **Updated:** 2026-12-02 10:58:52

## Objects

### dossiers2.common.DossierDescr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/common/DossierDescr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Dict", 
    "DossierDescr", 
    "Iterable", 
    "PLATFORM_ACHIEVEMENTS", 
    "TYPE_BLOCK_BUILDER", 
    "absolute_import", 
    "array", 
    "struct", 
    "viewitems"
  ]
}

### dossiers2.common.DossierDescr.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### dossiers2.common.DossierDescr.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.Dict"
}

### dossiers2.common.DossierDescr.DossierDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addLogRecord", 
    "addPopUp", 
    "checkPlatformAchievements", 
    "expand", 
    "getChanges", 
    "isBlockInLayout", 
    "isEmpty", 
    "makeCompDescr", 
    "popLogRecords", 
    "popPopUps", 
    "removeBlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierDescr.DossierDescr.addLogRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block, record, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.DossierDescr.addPopUp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.DossierDescr.checkPlatformAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disabledAchievements, oldDossierDescr, revertAchievements)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### dossiers2.common.DossierDescr.DossierDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.DossierDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.DossierDescr.isBlockInLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.DossierDescr.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.DossierDescr.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.DossierDescr.popLogRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.DossierDescr.popPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.DossierDescr.removeBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr"
}

### dossiers2.common.DossierDescr.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### dossiers2.common.DossierDescr.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.Iterable"
}

### dossiers2.common.DossierDescr.TYPE_BLOCK_BUILDER

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.DossierDescr.array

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

### dossiers2.common.DossierDescr.array.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(x)

Append new value x to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.buffer_info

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
  "owner_class": "dossiers2.common.DossierDescr.array"
}

**Additional Topics:** XML and Game Configuration

### dossiers2.common.DossierDescr.array.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

byteswap()

Byteswap all items of the array.  If the items in the array are not 1, 2,
4, or 8 bytes in size, RuntimeError is raised.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(x)

Return number of occurrences of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(array or iterable)

 Append items to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.fromfile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierDescr.array.fromlist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromlist(list)

Append items to array from list.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.fromstring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromstring(string)

Appends items from the string, interpreting it as an array of machine
values,as if it had been read from a file using the fromfile() method).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.fromunicode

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
  "owner_class": "dossiers2.common.DossierDescr.array"
}

**Additional Topics:** Localization and Text

### dossiers2.common.DossierDescr.array.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

index(x)

Return index of first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(i,x)

Insert a new item x into the array before position i.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop([i])

Return the i-th element and delete it from the array. i defaults to -1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierDescr.array.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(x)

Remove the first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reverse()

Reverse the order of the items in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.tofile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierDescr.array.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tolist() -> list

Convert array to an ordinary list with the same items.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.tostring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tostring() -> string

Convert the array to an array of machine values and return the string
representation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

### dossiers2.common.DossierDescr.array.tounicode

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
  "owner_class": "dossiers2.common.DossierDescr.array"
}

**Additional Topics:** Localization and Text

### dossiers2.common.DossierDescr.array.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierDescr.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierDescr.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- dossiers2.common.DossierDescr - **IMPORTS** -> struct (Runtime module namespace reference)
- dossiers2.common.DossierDescr.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dossiers2.common.DossierDescr.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- dossiers2.common.DossierDescr.Dict - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.Dict._gorg (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.addPopUp (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.checkPlatformAchievements (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.removeBlock (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.makeCompDescr (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.popLogRecords (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.isBlockInLayout (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.isEmpty (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.addLogRecord (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.popPopUps (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.DossierDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.fromlist (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.tounicode (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.reverse (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.index (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.read (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.pop (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.tofile (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.tostring (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.remove (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.extend (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.fromunicode (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.append (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.count (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.buffer_info (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.fromstring (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.insert (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.write (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.tolist (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.byteswap (Runtime class dictionary)
- dossiers2.common.DossierDescr.array - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.array.fromfile (Runtime class dictionary)
- dossiers2.common.DossierDescr.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- dossiers2.common.DossierDescr.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.common.DossierDescr.Iterable - **DECLARES_METHOD** -> dossiers2.common.DossierDescr.Iterable._gorg (Runtime class dictionary)