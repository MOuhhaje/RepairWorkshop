<?php

declare(strict_types=1);

function check(string $method, string $path, int $expected, string $kind, string $extraHeaders = ''): void
{
    $accept = $kind === 'spa' ? 'text/html' : ($kind === 'json' ? 'application/json' : '*/*');
    $context = stream_context_create(['http' => [
        'method' => $method,
        'header' => "Host: localhost\r\nAccept: $accept\r\n".$extraHeaders,
        'ignore_errors' => true,
        'follow_location' => 0,
        'timeout' => 10,
    ]]);
    $body = file_get_contents('http://gateway'.$path, false, $context);
    $headers = http_get_last_response_headers() ?: [];
    $actual = (int) explode(' ', $headers[0] ?? 'HTTP/1.1 0', 3)[1];
    $type = implode("\n", array_filter($headers, static fn ($h) => stripos($h, 'Content-Type:') === 0));
    $ok = $body !== false && $actual === $expected;
    if ($kind === 'spa' && $method !== 'HEAD') {
        $ok = $ok && str_contains((string) $body, $expected === 200 ? 'Socle technique' : 'Page indisponible');
    } elseif ($kind === 'json') {
        $ok = $ok && str_contains(strtolower($type), 'application/json') && is_array(json_decode((string) $body, true));
    } elseif ($kind === 'js') {
        $ok = $ok && str_contains(strtolower($type), 'javascript');
    }
    printf("%s %s -> %d %s\n", $method, $path, $actual, $ok ? 'PASS' : 'FAIL');
    if (!$ok) {
        exit(1);
    }
}

check('GET', '/up', 200, 'health');
check('GET', '/', 200, 'spa');
check('GET', '/login', 404, 'spa');
check('HEAD', '/login', 404, 'spa');
check('GET', '/register', 404, 'spa');
check('GET', '/verify-email', 404, 'spa');
check('GET', '/app/dashboard', 404, 'spa');
check('GET', '/portal', 404, 'spa');
check('GET', '/logo-symbol.svg', 200, 'other');
check('GET', '/_next/webpack-hmr', 403, 'other');
check('GET', '/_next/hmr?id=foundation-smoke', 403, 'other');
check('GET', '/_next/hmr', 403, 'other', "Origin: http://untrusted.example.test\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n");
check('GET', '/_next/hmr', 404, 'other', "Origin: http://localhost:8080\r\n");
check('GET', '/_next/hmr/unexpected', 404, 'other');
check('GET', '/src/main.tsx', 404, 'other');
check('GET', '/api/v1/__foundation_missing__', 404, 'json');
check('POST', '/login', 404, 'json');
check('POST', '/logout', 404, 'json');
check('GET', '/__unknown__', 404, 'other');
