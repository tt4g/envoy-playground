# External authorization (ext_authz) filter

* Example Repository: https://github.com/envoyproxy/examples/tree/v0.2.7/ext_authz
* Document: https://www.envoyproxy.io/docs/envoy/v1.39.3/start/sandboxes/ext_authz

## Start

```shell
$ docker compose up -d
```

> [!tip]
> The Envoy admin interface: `http://localhost:8902`

Request with authorization token:

```shell
$ curl -v -H "Authorization: Bearer token1" http://localhost:8080/service
```

If authorization token is invalid, returns HTTP 403 (Forbidden):

```shell
$ curl -v -H "Authorization: Bearer badtoken" http://localhost:8080/service
```

> [!tip]
> Check the
> [.container/authz-authorizer/data/users.json](.container/authz-authorizer/data/users.json)
> for other tokens.

## Down

```shell
$ docker compose down --volumes
```
