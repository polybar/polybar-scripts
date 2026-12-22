#!/bin/sh

# The Nano (XNO) account to watch, and a node RPC that answers "account_balance".
ADDRESS="nano_3t6k35gi95xu6tergt6p69ck76ogmitsa8mnijtpxm9fkcm736xtoncuohr3"
RPC="https://node.somenano.com/proxy"

response=$(curl -sf "$RPC" -H "Content-Type: application/json" -d "{\"action\":\"account_balance\",\"account\":\"$ADDRESS\"}")

# Amounts come in raw units: 1 XNO = 10^30 raw.
if balance=$(echo "$response" | jq -re '.balance | tonumber / 1e30' 2>/dev/null); then
    receivable=$(echo "$response" | jq -r '(.receivable // .pending // "0") | tonumber / 1e30')
    balance=$(LANG=C printf "%.4f" "$balance")
    receivable=$(LANG=C printf "%.4f" "$receivable")

    # Funds sent to the account that its wallet has not received yet.
    if [ "$receivable" != "0.0000" ]; then
        echo "#1 $balance XNO (+$receivable)"
    else
        echo "#1 $balance XNO"
    fi
else
    echo "#2"
fi
