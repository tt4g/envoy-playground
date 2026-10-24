# Local ratelimit

* Example Repository: https://github.com/envoyproxy/examples/blob/v0.2.9/local_ratelimit/
* Document: https://www.envoyproxy.io/docs/envoy/v1.40.1/start/sandboxes/local_ratelimit

## Start

```shell
$ docker compose up -d
```

> [!tip]
> The Envoy admin interface: `http://localhost:8902`

Two endpoints are exposed.
`http://localhost:8080/` is the upstream endpoint,
and `http://localhost:8903/stats/prometheus` exposes the Prometheus Metrics API
(admin interface).

A rate limit is set for both endpoints, allowing a maximum of 2 requests every
5 seconds.
See [.container/envoy/data/envoy/envoy-local-ratelimitlds.yml](.container/envoy/data/envoy/envoy-local-ratelimitlds.yml):

```yaml
typed_config:
  "@type": type.googleapis.com/envoy.extensions.filters.http.local_ratelimit.v3.LocalRateLimit
  stat_prefix: http_local_rate_limiter
  token_bucket:
  max_tokens: 2
  tokens_per_fill: 2
  fill_interval: 5s
```

Send 5 requests to the upstream endpoint.
The first 2 requests will succeed, but starting with the 3rd request, the
response will return a status code 429 with the `x-local-rate-limit: true` header.

```shell
for i in {1..5}; do
    echo "---${i}---";
    curl -si http://localhost:8080/;
    echo;
done
```

The Prometheus Metrics API also returns a response only for the first 2 requests and then enforces a rate limit starting on the 3rd request.

```shell
for i in {1..5}; do
    echo "---${i}---";
    curl -si http://localhost:8903/stats/prometheus \
        | grep -E "x-local-rate-limit|429|local_rate_limited";
    echo;
done
```

The rate limit is cleared for both endpoints after 5 seconds.

```shell
for i in {1..9}; do
    echo "---${i}---";
    curl -si http://localhost:8080/;
    echo;

    if [ $(($i % 3)) -eq 0 ]; then
        echo;
        echo 'Wait 5 seconds';
        echo;
        sleep 5;
    fi
done
```

## Down

```shell
$ docker compose down --volumes
```
