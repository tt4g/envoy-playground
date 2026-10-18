import hashlib
import re
from datetime import UTC, datetime

from aiohttp import web

################################################################################
#
# The codes in this section are copied from:
# https://github.com/envoyproxy/examples/blob/v0.2.9/cache/service.py#L17-L42
#
# Apache License 2.0: https://github.com/envoyproxy/examples/blob/v0.2.9/LICENSE

def _check_etag_header(request, computed_etag) -> bool:
    # Find all weak and strong etag values from If-None-Match header
    # because RFC 7232 allows multiple etag values in a single header.
    etags = re.findall(r'\*|(?:W/)?"[^"]*"', request.headers.get("If-None-Match", ""))
    if not etags:
        return False

    match = False
    if etags[0] == "*":
        match = True
    else:
        # Use a weak comparison when comparing entity-tags.
        def val(x: str) -> str:
            return x.removeprefix("W/")

        for etag in etags:
            if val(etag) == val(computed_etag):
                match = True
                break
    return match


def _compute_etag(body) -> str:
    hasher = hashlib.sha1()
    hasher.update(body.encode())
    return f'"{hasher.hexdigest()}"'

#
################################################################################



def _to_response(request, body, cache_control):
    computed_etag = _compute_etag(body)
    if _check_etag_header(request, computed_etag):
        return web.HTTPNotModified(headers={'ETag': computed_etag})

    response_datetime = datetime.now(UTC)
    body = f"{body}\n Response generated at: {response_datetime.strftime('%Y-%m-%dT%H:%M:%S.%f %z')}"

    return web.Response(
        text=body,
        status=200,
        headers={
            'Cache-Control': cache_control,
            'ETag': computed_etag,
        }
    )

routes = web.RouteTableDef()

@routes.get('/service/private')
async def now_private(request):
    return _to_response(
        request,
        "This is a private response, it will not be cached by Envoy (Cache-Control: private)",
        "private",
    )


@routes.get('/service/minute')
async def now_minute(request):
    return _to_response(
        request,
        "This response will stay fresh for one minute (Cache-Control: max-age=60)",
        "max-age=60",
    )


@routes.get('/service/no_cache')
async def now_no_cache(request):
    return _to_response(
        request,
        "This response can be cached, but it has to be validated on each request (Cache-Control: max-age=0, no-cache)",
        "max-age=0, no-cache",
    )


if __name__ == '__main__':
    app = web.Application()
    app.add_routes(routes)
    web.run_app(app, host='0.0.0.0', port=8081)
