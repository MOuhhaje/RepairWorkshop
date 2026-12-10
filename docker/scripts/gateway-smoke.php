<?php

declare(strict_types=1);

function check(string $method, string $path, int $expected, string $kind): void
{
    $accept = $kind === 'spa' ? 'text/html' : ($kind === 'json' ? 'application/json' : '*/*');
    $context = stream_context_create(['http' => [
        'method' => $method,
        'header' => "Host: localhost\r\nAccept: $accept\r\n",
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
        $ok = $ok && str_contains((string) $body, 'id="root"');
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
check('GET', '/login', 200, 'spa');
check('HEAD', '/login', 200, 'spa');
check('GET', '/register', 200, 'spa');
check('GET', '/verify-email', 200, 'spa');
check('GET', '/app/dashboard', 200, 'spa');
check('GET', '/portal', 200, 'spa');
check('GET', '/@vite/client', 200, 'js');
check('GET', '/api/v1/__foundation_missing__', 404, 'json');
check('POST', '/login', 404, 'json');
check('POST', '/logout', 404, 'json');
check('GET', '/__unknown__', 404, 'other');
