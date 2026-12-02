# helpers.RSSDownloader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/helpers.RSSDownloader
- **Objects:** 13
- **Updated:** 2026-12-02 11:18:12

## Objects

### helpers.RSSDownloader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/RSSDownloader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_WARNING", 
    "RSSDownloader", 
    "_WorkerThread", 
    "absolute_import", 
    "feedparser", 
    "g_downloader", 
    "helpers", 
    "init", 
    "threading"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.RSSDownloader.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### helpers.RSSDownloader.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### helpers.RSSDownloader.RSSDownloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "UPDATE_INTERVAL", 
    "_RSSDownloader__update", 
    "destroy", 
    "download", 
    "isBusy", 
    "lastRSS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.RSSDownloader.RSSDownloader._RSSDownloader__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.RSSDownloader.RSSDownloader"
}

**Additional Topics:** Equipment and Consumables

### helpers.RSSDownloader.RSSDownloader.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.RSSDownloader.RSSDownloader"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### helpers.RSSDownloader.RSSDownloader.download

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.RSSDownloader.RSSDownloader"
}

**Additional Topics:** Equipment and Consumables

### helpers.RSSDownloader.RSSDownloader.isBusy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.RSSDownloader.RSSDownloader"
}

**Additional Topics:** Equipment and Consumables

### helpers.RSSDownloader.RSSDownloader.lastRSS

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.RSSDownloader.RSSDownloader"
}

**Additional Topics:** Equipment and Consumables

### helpers.RSSDownloader._WorkerThread

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "run"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.RSSDownloader._WorkerThread.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.RSSDownloader._WorkerThread"
}

**Additional Topics:** Equipment and Consumables

### helpers.RSSDownloader.g_downloader

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_RSSDownloader__lastRSS", 
      "type": "helpers.feedparser.FeedParserDict"
    }, 
    {
      "name": "_RSSDownloader__onCompleteCallbacks", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_RSSDownloader__thread", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_RSSDownloader__lastDownloadTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_RSSDownloader__cbID", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "helpers.RSSDownloader.RSSDownloader"
}

**Additional Topics:** Equipment and Consumables

### helpers.RSSDownloader.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- helpers.RSSDownloader.RSSDownloader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.RSSDownloader.RSSDownloader - **DECLARES_PROPERTY** -> helpers.RSSDownloader.RSSDownloader.isBusy (Runtime property descriptor)
- helpers.RSSDownloader.RSSDownloader - **DECLARES_METHOD** -> helpers.RSSDownloader.RSSDownloader._RSSDownloader__update (Runtime class dictionary)
- helpers.RSSDownloader.RSSDownloader - **DECLARES_METHOD** -> helpers.RSSDownloader.RSSDownloader.download (Runtime class dictionary)
- helpers.RSSDownloader.RSSDownloader - **DECLARES_METHOD** -> helpers.RSSDownloader.RSSDownloader.destroy (Runtime class dictionary)
- helpers.RSSDownloader.RSSDownloader - **DECLARES_PROPERTY** -> helpers.RSSDownloader.RSSDownloader.lastRSS (Runtime property descriptor)
- helpers.RSSDownloader - **IMPORTS** -> threading (Runtime module namespace reference)
- helpers.RSSDownloader - **IMPORTS** -> helpers.feedparser (Runtime module namespace reference)
- helpers.RSSDownloader - **IMPORTS** -> helpers (Runtime module namespace reference)
- helpers.RSSDownloader - **EXPOSES_RUNTIME_INSTANCE** -> helpers.RSSDownloader.RSSDownloader (Instance found in module global namespace)
- helpers.RSSDownloader._WorkerThread - **INHERITS** -> threading.Thread (Runtime class __bases__)
- helpers.RSSDownloader._WorkerThread - **DECLARES_METHOD** -> helpers.RSSDownloader._WorkerThread.run (Runtime class dictionary)
- helpers.RSSDownloader - **IMPORTS** -> BigWorld (Runtime module namespace reference)