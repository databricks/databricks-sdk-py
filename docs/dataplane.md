# Data Plane APIs

Some APIs such as Model Serving support direct Data Plane access for higher throughput and lower latency requests. 
To access Data Plane access, a dedicated short-lived OAuth token must be used. The SDK is able to generate and refresh 
such tokens transparently for the user.

## Prerequisites
Databricks SDK must be configured using a supported OAuth token. For more information, see
[Supported Databricks authentication types](https://docs.databricks.com/en/dev-tools/auth/index.html)

The desired service or endpoint must have direct Data Plane access enabled.

## Usage
Databricks SDK provides a separate service to be used for Data Plane access, which includes a `_data_plane` suffix.
This service contains the subset of the methods for the original service which are supported in the Data Plane.

Example:

```python
from databricks.sdk import WorkspaceClient
# Control Plane
w = WorkspaceClient()
w.serving_endpoints.query(...)
# Data Plane
w.serving_endpoints_data_plane.query(...)
```

## Caching
Each `WorkspaceClient` caches the Data Plane details of an endpoint (its URL and the authorization details for its
token) and the Data Plane tokens it gets for the endpoint. Reuse one client where you can, because a new client looks
the endpoint up and gets a token again. Concurrent first calls for the same endpoint on one client share a single
lookup: the other calls wait for it and then use its result. Failures are not cached, so if the lookup fails, the
next waiting call looks the endpoint up again. A call that waits more than 5 minutes for a lookup sends its own.
