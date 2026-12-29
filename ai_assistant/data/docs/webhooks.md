# Webhook Event Delivery

When a task is created or updated, the service sends a webhook to the subscriber URL. The handler must return an HTTP 2xx response within five seconds. If a request fails or times out, the service retries up to three times. Use event_id to prevent duplicate processing of the same event.
