# helpers.web.downloader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/helpers.web.downloader
- **Objects:** 6
- **Updated:** 2026-12-02 11:18:22

## Objects

### helpers.web.downloader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/web/downloader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IDownloader"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.web.downloader.IDownloader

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

### helpers.web.downloader.IDownloader.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.downloader.IDownloader"
}

**Additional Topics:** Equipment and Consumables

### helpers.web.downloader.IDownloader.download

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.downloader.IDownloader"
}

**Additional Topics:** Equipment and Consumables

### helpers.web.downloader.IDownloader.downloadLowPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.downloader.IDownloader"
}

**Additional Topics:** Equipment and Consumables

### helpers.web.downloader.IDownloader.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.web.downloader.IDownloader"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- helpers.web.downloader.IDownloader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.web.downloader.IDownloader - **DECLARES_METHOD** -> helpers.web.downloader.IDownloader.downloadLowPriority (Runtime class dictionary)
- helpers.web.downloader.IDownloader - **DECLARES_PROPERTY** -> helpers.web.downloader.IDownloader.stopped (Runtime property descriptor)
- helpers.web.downloader.IDownloader - **DECLARES_METHOD** -> helpers.web.downloader.IDownloader.download (Runtime class dictionary)
- helpers.web.downloader.IDownloader - **DECLARES_METHOD** -> helpers.web.downloader.IDownloader.close (Runtime class dictionary)