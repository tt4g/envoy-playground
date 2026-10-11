# This file is copied from:
# https://github.com/envoyproxy/examples/blob/v0.2.7/ext_authz/upstream/service/service.py
#
# Apache License 2.0: https://github.com/envoyproxy/examples/blob/v0.2.7/LICENSE


from aiohttp import web

routes = web.RouteTableDef()


@routes.get("/service")
async def get(request):
    return web.Response(
        text=f"Hello {request.headers.get('x-current-user')} from behind Envoy!"
    )


if __name__ == "__main__":
    app = web.Application()
    app.add_routes(routes)
    web.run_app(app, host="0.0.0.0", port=8081)
