#!/bin/sh
set -eu
# GitHub-hosted Linux x86_64; exact upstream assets and registry-reported SHA256.
test "$(uname -m)" = x86_64
bin=$1
mkdir -p "$bin"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
install_tool() {
    name=$1 url=$2 sha=$3
    curl --fail --silent --show-error --location --retry 3 --proto '=https' "$url" -o "$tmp/$name.tar.gz"
    printf '%s  %s\n' "$sha" "$tmp/$name.tar.gz" | sha256sum -c -
    tar -xzf "$tmp/$name.tar.gz" -C "$tmp" "$name"
    install -m 0755 "$tmp/$name" "$bin/$name"
}
install_tool gitleaks https://github.com/gitleaks/gitleaks/releases/download/v8.30.1/gitleaks_8.30.1_linux_x64.tar.gz 551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb
install_tool trivy https://github.com/aquasecurity/trivy/releases/download/v0.77.0/trivy_0.77.0_Linux-64bit.tar.gz c9504e6ff8184b91e8e7266c84ad8538f76347f1e5488e07cb083855883cd9a6
install_tool syft https://github.com/anchore/syft/releases/download/v1.57.2/syft_1.57.2_linux_amd64.tar.gz ad92bd3ec1b94a3df01d4d0aec199afa9c42b72e86da436ff5f837914d32706b
"$bin/gitleaks" version
"$bin/trivy" --version
"$bin/syft" version
