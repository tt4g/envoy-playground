# Edge Proxy

## Start

```shell
$ docker compose up -d
```

Visit `http://localhost:8080` (round robin proxy).

The Envoy admin interface: `http://localhost:8902`

## Down

```shell
$ docker compose down --volumes
```
