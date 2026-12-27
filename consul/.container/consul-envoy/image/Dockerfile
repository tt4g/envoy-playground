# Use supported version Envoy.
# See: https://developer.hashicorp.com/consul/docs/reference/proxy/envoy#envoy-and-consul-client-agent
# Snapshot:
#   https://github.com/hashicorp/web-unified-docs/blob/5cfc711eb66d05992bc980a9542890e20430a1f4/content/consul/v2.1.x/content/docs/reference/proxy/envoy.mdx#envoy-and-consul-client-agent
#   https://github.com/hashicorp/web-unified-docs/blob/5cfc711eb66d05992bc980a9542890e20430a1f4/content/consul/global/partials/tables/compatibility/envoy/standard-release.mdx
FROM envoyproxy/envoy:v1.39.6 AS envoy-bin

FROM hashicorp/consul:2.1.1-ubi

COPY --from=envoy-bin /usr/local/bin/envoy /usr/bin/envoy
