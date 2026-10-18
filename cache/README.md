# Cache filter

* Example Repository: https://github.com/envoyproxy/examples/blob/v0.2.9/cache/
* Document: https://www.envoyproxy.io/docs/envoy/v1.40.0/start/sandboxes/cache

## Start

```shell
$ docker compose up -d
```

> [!tip]
> The Envoy admin interface: `http://localhost:8902`

Available URLs:

* `http://localhost:8080/service/private`

    Since this response is private, Envoy does not cache it.

    ```shell
    $ curl -i http://localhost:8080/service/private
    ```

    > [!note]
    > Note that if an HTTP client sends an `If-None-Match` header, HTTP `302`
    > response is returned, so the WEB browser will display the cached first
    > response.

* `http://localhost:8080/service/minute`

    This response is cached by Envoy for 1 minute.
    When Envoy’s cache expires, a response is returned from the endpoint.
    However, the endpoint also verify the HTTP client cache of the content based
    on the `If-None-Match` header. If the cache is valid, it returns the
    response using the cached data. Otherwise, it returns a new response.

    ```shell
    $ curl -i http://localhost:8080/service/minute
    ```

* `http://localhost:8080/service/no_cache`

    This response is cached by Envoy, but if the `If-None-Match` header does not
    match, a new response will be returned from the endpoint.

    ```shell
    $ curl -i -H "If-None-Match: deadbeef" http://localhost:8080/service/no_cache
    ```

## Down

```shell
$ docker compose down --volumes
```
