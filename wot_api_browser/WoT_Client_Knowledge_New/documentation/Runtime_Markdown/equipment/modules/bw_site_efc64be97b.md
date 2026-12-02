# bw_site

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/bw_site
- **Objects:** 22
- **Updated:** 2026-12-02 10:57:51

## Objects

### bw_site

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/bw_site.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "BWAutoImport", 
    "BWLogging", 
    "BWUtil", 
    "BigWorld", 
    "DEFAULT_ENCODING", 
    "NOARCH_SUFFIX", 
    "NOTICE_MSG", 
    "PLATFORM_SUFFIX", 
    "ResMgr", 
    "_Helper", 
    "_init_pathinfo", 
    "absolute_import", 
    "addpackage", 
    "addsitedir", 
    "addsitepackages", 
    "builtins", 
    "bwdeprecations", 
    "fnmatch", 
    "getsitepackages", 
    "logging", 
    "main", 
    "os", 
    "patch_future_builtins_open", 
    "print_function", 
    "pydoc", 
    "resMgrDirExists", 
    "resMgrListDir", 
    "revert_builtin_open_patch", 
    "set_builtin_open_patch", 
    "set_default_encoding", 
    "set_helper", 
    "set_threading_bootstrap", 
    "set_twisted_reactor", 
    "setup_paths", 
    "sys", 
    "traceback"
  ]
}

### bw_site.DEFAULT_ENCODING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

utf-8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### bw_site.NOARCH_SUFFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

win64/noarch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### bw_site.NOTICE_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bw_site.PLATFORM_SUFFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

win64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration

### bw_site._Helper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### bw_site._init_pathinfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### bw_site.addpackage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sitedir, name, known_paths)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Resources and Configuration

### bw_site.addsitedir

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bw_site.addsitepackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (known_paths)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Resources and Configuration

### bw_site.getsitepackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Resources and Configuration

### bw_site.main

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bw_site.patch_future_builtins_open

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### bw_site.resMgrDirExists

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### bw_site.resMgrListDir

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### bw_site.revert_builtin_open_patch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bw_site.set_builtin_open_patch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bw_site.set_default_encoding

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bw_site.set_helper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bw_site.set_threading_bootstrap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bw_site.set_twisted_reactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bw_site.setup_paths

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

## Relationships

- bw_site._Helper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bw_site - **IMPORTS** -> __builtin__ (Runtime module namespace reference)
- bw_site - **IMPORTS** -> BWUtil (Runtime module namespace reference)
- bw_site - **IMPORTS** -> BWAutoImport (Runtime module namespace reference)
- bw_site - **IMPORTS** -> BWLogging (Runtime module namespace reference)
- bw_site - **IMPORTS** -> sys (Runtime module namespace reference)
- bw_site - **IMPORTS** -> logging (Runtime module namespace reference)
- bw_site - **IMPORTS** -> traceback (Runtime module namespace reference)
- bw_site - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- bw_site - **IMPORTS** -> pydoc (Runtime module namespace reference)
- bw_site - **IMPORTS** -> bwdeprecations (Runtime module namespace reference)
- bw_site - **IMPORTS** -> fnmatch (Runtime module namespace reference)
- bw_site - **IMPORTS** -> os (Runtime module namespace reference)
- bw_site - **IMPORTS** -> BigWorld (Runtime module namespace reference)