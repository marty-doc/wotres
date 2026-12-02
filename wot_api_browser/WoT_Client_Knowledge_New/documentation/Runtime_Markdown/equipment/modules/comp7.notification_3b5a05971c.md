# comp7.notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.notification
- **Objects:** 1
- **Updated:** 2026-12-02 10:58:28

## Objects

### comp7.notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/notification/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "actions_handlers", 
    "decorators", 
    "listeners"
  ]
}

**Additional Topics:** Social Features and Communication

## Relationships

- comp7.notification - **IMPORTS** -> comp7.notification.listeners (Runtime module namespace reference)
- comp7.notification - **IMPORTS** -> comp7.notification.actions_handlers (Runtime module namespace reference)
- comp7.notification - **IMPORTS** -> comp7.notification.decorators (Runtime module namespace reference)