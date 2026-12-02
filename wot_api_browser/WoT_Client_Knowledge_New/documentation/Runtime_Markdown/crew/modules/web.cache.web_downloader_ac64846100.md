# web.cache.web_downloader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/web.cache.web_downloader
- **Objects:** 17
- **Updated:** 2026-12-02 11:23:39

## Objects

### web.cache.web_downloader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/cache/web_downloader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IDownloader", 
    "WebDownloader", 
    "_HttpOpenUrlJob", 
    "absolute_import", 
    "nextTick", 
    "partial", 
    "threads", 
    "time"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.IDownloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "close", 
    "download", 
    "downloadLowPriority", 
    "stopped"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.IDownloader.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_downloader.IDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.IDownloader.download

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_downloader.IDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.IDownloader.downloadLowPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_downloader.IDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.IDownloader.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_downloader.IDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.WebDownloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_WebDownloader__onDownload", 
    "close", 
    "download", 
    "downloadLowPriority", 
    "setPause", 
    "stopped"
  ], 
  "bases": [
    "helpers.web.downloader.IDownloader"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.WebDownloader._WebDownloader__onDownload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback, data, lastModified, expires)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_downloader.WebDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.WebDownloader.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_downloader.WebDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.WebDownloader.download

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_downloader.WebDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.WebDownloader.downloadLowPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_downloader.WebDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.WebDownloader.setPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_downloader.WebDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.WebDownloader.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_downloader.WebDownloader"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader._HttpOpenUrlJob

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doWork"
  ], 
  "bases": [
    "helpers.threads.Job"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader._HttpOpenUrlJob.doWork

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_downloader._HttpOpenUrlJob"
}

**Additional Topics:** Equipment and Consumables

### web.cache.web_downloader.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### web.cache.web_downloader.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.cache.web_downloader.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.cache.web_downloader.IDownloader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.cache.web_downloader.IDownloader - **DECLARES_METHOD** -> web.cache.web_downloader.IDownloader.downloadLowPriority (Runtime class dictionary)
- web.cache.web_downloader.IDownloader - **DECLARES_PROPERTY** -> web.cache.web_downloader.IDownloader.stopped (Runtime property descriptor)
- web.cache.web_downloader.IDownloader - **DECLARES_METHOD** -> web.cache.web_downloader.IDownloader.download (Runtime class dictionary)
- web.cache.web_downloader.IDownloader - **DECLARES_METHOD** -> web.cache.web_downloader.IDownloader.close (Runtime class dictionary)
- web.cache.web_downloader._HttpOpenUrlJob - **INHERITS** -> helpers.threads.Job (Runtime class __bases__)
- web.cache.web_downloader._HttpOpenUrlJob - **DECLARES_METHOD** -> web.cache.web_downloader._HttpOpenUrlJob.doWork (Runtime class dictionary)
- web.cache.web_downloader - **IMPORTS** -> helpers.threads (Runtime module namespace reference)
- web.cache.web_downloader - **IMPORTS** -> time (Runtime module namespace reference)
- web.cache.web_downloader.WebDownloader - **INHERITS** -> helpers.web.downloader.IDownloader (Runtime class __bases__)
- web.cache.web_downloader.WebDownloader - **DECLARES_METHOD** -> web.cache.web_downloader.WebDownloader.downloadLowPriority (Runtime class dictionary)
- web.cache.web_downloader.WebDownloader - **DECLARES_METHOD** -> web.cache.web_downloader.WebDownloader.setPause (Runtime class dictionary)
- web.cache.web_downloader.WebDownloader - **DECLARES_PROPERTY** -> web.cache.web_downloader.WebDownloader.stopped (Runtime property descriptor)
- web.cache.web_downloader.WebDownloader - **DECLARES_METHOD** -> web.cache.web_downloader.WebDownloader.close (Runtime class dictionary)
- web.cache.web_downloader.WebDownloader - **DECLARES_METHOD** -> web.cache.web_downloader.WebDownloader.download (Runtime class dictionary)
- web.cache.web_downloader.WebDownloader - **DECLARES_METHOD** -> web.cache.web_downloader.WebDownloader._WebDownloader__onDownload (Runtime class dictionary)