# Script: info-nano-balance

A script that displays the balance of a Nano (XNO) account, read from a Nano node with the [`account_balance`](https://docs.nano.org/commands/rpc-protocol/#account_balance) RPC call. Funds that were sent to the account but not received by its wallet yet are shown in brackets.

![info-nano-balance](screenshots/1.png)


## Dependencies

* `curl`
* `jq`


## Configuration

Set `ADDRESS` to the account you want to watch (`nano_...`).

`RPC` is the node to ask. The default is the public proxy of [SomeNano](https://node.somenano.com/proxy), which needs no key. If you run your own node, use its RPC address instead, e.g. `http://127.0.0.1:7076`.

`#2` is shown when the node cannot be reached or does not know the account (it has never received anything).


## Module

```ini
[module/info-nano-balance]
type = custom/script
exec = ~/polybar-scripts/info-nano-balance.sh
interval = 300
```
