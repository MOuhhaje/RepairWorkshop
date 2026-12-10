<?php

namespace Tests\Acceptance\Fixtures;

use Illuminate\Contracts\Queue\ShouldQueue;
use Illuminate\Support\Facades\Cache;
use RuntimeException;

class FoundationSmokeJob implements ShouldQueue
{
    public int $tries = 1;

    public int $timeout = 60;

    public function __construct(public string $marker, public bool $failFirst = false)
    {
    }

    public function handle(): void
    {
        if (getenv('DB_DATABASE') !== 'repairflow_test' || getenv('DB_HOST') !== 'db') {
            throw new RuntimeException('FT fixture outside test database');
        }

        $cache = Cache::store('database');
        if ($this->failFirst && ! $cache->get('ft-recovery-authorized')) {
            throw new RuntimeException('FT intentional failure');
        }
        $cache->put($this->marker, 'processed', 300);
    }
}
