# SaaS Support Demo

## Account Management

Users can change their display name and interface language in Account Settings. Changes are applied after selecting Save. To change the email address, open the Security tab and confirm the new address using the link in the email. If the email does not arrive, check the spam folder. If account access is lost, contact support.

Two-factor authentication can be enabled with an authenticator application. After setup, save the recovery codes in a secure place. Each recovery code can be used once. If the device is lost, account access can be restored with a saved recovery code.

## Project Management

A project owner can invite members by email and assign roles. An administrator manages project settings, an editor creates and modifies tasks, and a viewer has read-only access. Role changes take effect after saving. Removing a member does not delete tasks created by that member.

Archiving a project hides it from the active project list while preserving tasks and comments. Only the project owner can restore an archived project from the archived projects list.

## Notifications

Notifications for new comments and task status changes can be enabled separately in Project Settings under Notifications. A user can select email delivery or in-app delivery. Notification preferences apply only to the current user.

Quiet mode temporarily disables notifications. Specify the start and end time in your local timezone. Critical account-security notifications continue while quiet mode is enabled.

## Webhook Delivery

To configure webhooks, open Project Settings, then Integrations, then Webhooks. Select Add subscription, enter an HTTPS handler URL, and choose event types. After saving, send a test event using Check connection.

When a task is created or changed, the service sends a webhook to the subscriber URL. The handler must return HTTP 2xx within five seconds. If the request fails or times out, the service retries up to three times. Use event_id to prevent duplicate event processing.

## Data Export

The project owner can download all tasks in CSV or JSON format. Open Project Settings, then Export, and select a format. When the file is ready, a download link appears in notifications. Members without the owner role cannot start an export.

## API Usage

Create an API key in integration settings. Store the key on a server and never expose it in client-side JavaScript. If a key is compromised, revoke it and create a replacement. The API allows up to 60 requests per minute per key. When the limit is exceeded, it returns HTTP 429. Follow the Retry-After header before retrying.

## Support Requests

When creating a support request, provide the project name, problem description, and steps to reproduce it. Do not attach passwords, API keys, or recovery codes. Request history is available in the Support section. An operator response appears in the request record.
