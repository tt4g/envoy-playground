# Envoy Consul Integration

* Consul document
  * [Deploy Consul on VMs | Consul | HashiCorp Developer](https://developer.hashicorp.com/consul/tutorials/get-started-vms/virtual-machine-gs-deploy)

    GitHub: https://github.com/hashicorp-education/learn-consul-get-started-vms (https://github.com/hashicorp-education/learn-consul-get-started-vms/tree/212b96d329f859934b0a3a24d51b1d3d6c3933ac)

  * [Envoy proxy configuration reference | Consul | HashiCorp Developer](https://developer.hashicorp.com/consul/docs/reference/proxy/envoy)

    Snapshot: https://github.com/hashicorp/web-unified-docs/blob/5cfc711eb66d05992bc980a9542890e20430a1f4/content/consul/v2.1.x/content/docs/reference/proxy/envoy.mdx

  * [Consul on Docker | Consul | HashiCorp Developer](https://developer.hashicorp.com/consul/docs/docker)

    Snapshot: https://github.com/hashicorp/web-unified-docs/blob/5cfc711eb66d05992bc980a9542890e20430a1f4/content/consul/v2.1.x/content/docs/docker.mdx

## Start

Start web, api-v1 and api-v2 and call API.

```shell
$ docker compose --profile success up -d

$ curl http://localhost:9091/
```

You can visit Consul WEB UI: `http://localhost:8500/`

Stop success api-v2 and run fail api-v2.

```shell
$ docker compose --profile success down
$ docker compose --profile fail up -d

$ curl http://localhost:9091/
```

## Down

```shell
$ docker compose --profile "*" down --volumes
```
