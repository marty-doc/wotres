# notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/notification
- **Objects:** 1
- **Updated:** 2026-12-02 11:22:05

## Objects

### notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AlertController", 
    "BaseMessagesController", 
    "BaseNotificationView", 
    "NotificationListView", 
    "NotificationMVC", 
    "NotificationPopUpViewer", 
    "NotificationsCollection", 
    "NotificationsCounter", 
    "NotificationsModel", 
    "absolute_import", 
    "actions_handlers", 
    "decorators", 
    "listeners", 
    "settings", 
    "utils"
  ]
}

**Additional Topics:** Social Features and Communication

## Relationships

- notification - **IMPORTS** -> notification.NotificationListView (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.AlertController (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.settings (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.NotificationsModel (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.NotificationsCounter (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.BaseMessagesController (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.listeners (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.actions_handlers (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.NotificationPopUpViewer (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.BaseNotificationView (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.NotificationsCollection (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.decorators (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.utils (Runtime module namespace reference)
- notification - **IMPORTS** -> notification.NotificationMVC (Runtime module namespace reference)