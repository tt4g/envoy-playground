[envoy](https://www.envoyproxy.io/) playground.

# Edge Proxy

## Start

```shell
$ docker compose --profile edge up -d
```

Visit `http://localhost:8080` (round robin proxy).

The Envoy admin interface: `http://localhost:8902`

## Down

```shell
$ docker compose --profile edge down --volumes
```
