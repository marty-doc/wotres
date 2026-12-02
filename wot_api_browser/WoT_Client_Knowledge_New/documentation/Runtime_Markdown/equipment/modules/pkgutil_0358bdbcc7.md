# pkgutil

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/pkgutil
- **Objects:** 35
- **Updated:** 2026-12-02 11:22:28

## Objects

### pkgutil

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/pkgutil.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ImpImporter", 
    "ImpLoader", 
    "ModuleType", 
    "extend_path", 
    "find_loader", 
    "get_data", 
    "get_importer", 
    "get_loader", 
    "imp", 
    "iter_importer_modules", 
    "iter_importers", 
    "iter_modules", 
    "iter_zipimport_modules", 
    "os", 
    "read_code", 
    "simplegeneric", 
    "sys", 
    "walk_packages", 
    "zipimport", 
    "zipimporter"
  ]
}

### pkgutil.ImpImporter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "find_module", 
    "iter_modules"
  ], 
  "bases": []
}

### pkgutil.ImpImporter.find_module

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpImporter"
}

### pkgutil.ImpImporter.iter_modules

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpImporter"
}

### pkgutil.ImpLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_fix_name", 
    "_get_delegate", 
    "_reopen", 
    "code", 
    "get_code", 
    "get_data", 
    "get_filename", 
    "get_source", 
    "is_package", 
    "load_module", 
    "source"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills

### pkgutil.ImpLoader._fix_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fullname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpLoader"
}

**Additional Topics:** Crew and Skills

### pkgutil.ImpLoader._get_delegate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpLoader"
}

**Additional Topics:** Crew and Skills

### pkgutil.ImpLoader._reopen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpLoader"
}

**Additional Topics:** Crew and Skills

### pkgutil.ImpLoader.get_code

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpLoader"
}

**Additional Topics:** Crew and Skills

### pkgutil.ImpLoader.get_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pathname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpLoader"
}

**Additional Topics:** Crew and Skills

### pkgutil.ImpLoader.get_filename

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpLoader"
}

**Additional Topics:** Crew and Skills

### pkgutil.ImpLoader.get_source

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpLoader"
}

**Additional Topics:** Crew and Skills

### pkgutil.ImpLoader.is_package

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fullname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpLoader"
}

**Additional Topics:** Crew and Skills, File System and Packages, Resources and Configuration

### pkgutil.ImpLoader.load_module

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fullname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.ImpLoader"
}

**Additional Topics:** Crew and Skills

### pkgutil.ModuleType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

module(name[, doc])

Create a module object.
The name must be a string; the optional doc argument can have any type.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### pkgutil.extend_path

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### pkgutil.find_loader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullname)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### pkgutil.get_data

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (package, resource)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pkgutil.get_importer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path_item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pkgutil.get_loader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module_or_name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills

### pkgutil.iter_importer_modules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kw)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pkgutil.iter_importers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullname=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pkgutil.iter_modules

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path=, prefix=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pkgutil.iter_zipimport_modules

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pkgutil.read_code

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stream)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pkgutil.simplegeneric

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pkgutil.walk_packages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path=, prefix=, onerror=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Resources and Configuration

### pkgutil.zipimporter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

zipimporter(archivepath) -> zipimporter object

Create a new zipimporter instance. 'archivepath' must be a path to
a zipfile, or to a specific path inside a zipfile. For example, it can be
'/tmp/myimport.zip', or '/tmp/myimport.zip/mydirectory', if mydirectory is a
valid directory inside the archive.

'ZipImportError is raised if 'archivepath' doesn't point to a valid Zip
archive.

The 'archive' attribute of zipimporter objects contains the name of the
zipfile targeted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_files", 
    "archive", 
    "find_module", 
    "get_code", 
    "get_data", 
    "get_filename", 
    "get_source", 
    "is_package", 
    "load_module", 
    "prefix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** File System and Packages

### pkgutil.zipimporter.find_module

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

find_module(fullname, path=None) -> self or None.

Search for a module specified by 'fullname'. 'fullname' must be the
fully qualified (dotted) module name. It returns the zipimporter
instance itself if the module was found, or None if it wasn't.
The optional 'path' argument is ignored -- it's there for compatibility
with the importer protocol.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.zipimporter"
}

**Additional Topics:** File System and Packages, Networking and Protocols

### pkgutil.zipimporter.get_code

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get_code(fullname) -> code object.

Return the code object for the specified module. Raise ZipImportError
if the module couldn't be found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.zipimporter"
}

### pkgutil.zipimporter.get_data

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get_data(pathname) -> string with file data.

Return the data associated with 'pathname'. Raise IOError if
the file wasn't found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.zipimporter"
}

**Additional Topics:** File System and Packages

### pkgutil.zipimporter.get_filename

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get_filename(fullname) -> filename string.

Return the filename for the specified module.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.zipimporter"
}

### pkgutil.zipimporter.get_source

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get_source(fullname) -> source string.

Return the source code for the specified module. Raise ZipImportError
if the module couldn't be found, return None if the archive does
contain the module, but has no source for it.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.zipimporter"
}

**Additional Topics:** File System and Packages

### pkgutil.zipimporter.is_package

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

is_package(fullname) -> bool.

Return True if the module specified by fullname is a package.
Raise ZipImportError if the module couldn't be found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.zipimporter"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### pkgutil.zipimporter.load_module

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

load_module(fullname) -> module.

Load the module specified by 'fullname'. 'fullname' must be the
fully qualified (dotted) module name. It returns the imported
module, or raises ZipImportError if it wasn't found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "pkgutil.zipimporter"
}

## Relationships

- pkgutil.ImpImporter - **DECLARES_METHOD** -> pkgutil.ImpImporter.iter_modules (Runtime class dictionary)
- pkgutil.ImpImporter - **DECLARES_METHOD** -> pkgutil.ImpImporter.find_module (Runtime class dictionary)
- pkgutil - **IMPORTS** -> sys (Runtime module namespace reference)
- pkgutil.ImpLoader - **DECLARES_METHOD** -> pkgutil.ImpLoader._get_delegate (Runtime class dictionary)
- pkgutil.ImpLoader - **DECLARES_METHOD** -> pkgutil.ImpLoader.get_source (Runtime class dictionary)
- pkgutil.ImpLoader - **DECLARES_METHOD** -> pkgutil.ImpLoader._reopen (Runtime class dictionary)
- pkgutil.ImpLoader - **DECLARES_METHOD** -> pkgutil.ImpLoader.is_package (Runtime class dictionary)
- pkgutil.ImpLoader - **DECLARES_METHOD** -> pkgutil.ImpLoader.get_data (Runtime class dictionary)
- pkgutil.ImpLoader - **DECLARES_METHOD** -> pkgutil.ImpLoader.load_module (Runtime class dictionary)
- pkgutil.ImpLoader - **DECLARES_METHOD** -> pkgutil.ImpLoader._fix_name (Runtime class dictionary)
- pkgutil.ImpLoader - **DECLARES_METHOD** -> pkgutil.ImpLoader.get_filename (Runtime class dictionary)
- pkgutil.ImpLoader - **DECLARES_METHOD** -> pkgutil.ImpLoader.get_code (Runtime class dictionary)
- pkgutil - **IMPORTS** -> zipimport (Runtime module namespace reference)
- pkgutil - **IMPORTS** -> imp (Runtime module namespace reference)
- pkgutil.zipimporter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pkgutil.zipimporter - **DECLARES_METHOD** -> pkgutil.zipimporter.get_source (Runtime class dictionary)
- pkgutil.zipimporter - **DECLARES_METHOD** -> pkgutil.zipimporter.find_module (Runtime class dictionary)
- pkgutil.zipimporter - **DECLARES_METHOD** -> pkgutil.zipimporter.get_data (Runtime class dictionary)
- pkgutil.zipimporter - **DECLARES_METHOD** -> pkgutil.zipimporter.load_module (Runtime class dictionary)
- pkgutil.zipimporter - **DECLARES_METHOD** -> pkgutil.zipimporter.get_code (Runtime class dictionary)
- pkgutil.zipimporter - **DECLARES_METHOD** -> pkgutil.zipimporter.is_package (Runtime class dictionary)
- pkgutil.zipimporter - **DECLARES_METHOD** -> pkgutil.zipimporter.get_filename (Runtime class dictionary)
- pkgutil.ModuleType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pkgutil - **IMPORTS** -> os (Runtime module namespace reference)