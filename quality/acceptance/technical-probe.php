<?php

use Illuminate\Contracts\Console\Kernel;
use Illuminate\Support\Facades\Cache;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Queue;
use Tests\Acceptance\Fixtures\FoundationSmokeJob;

require 'vendor/autoload.php';
$app = require 'bootstrap/app.php';
$app->make(Kernel::class)->bootstrap();

if (getenv('REPAIRFLOW_FT_DDL') !== '1' || config('database.connections.mysql.host') !== 'db'
    || DB::selectOne('SELECT DATABASE() AS db')->db !== 'repairflow_test') {
    throw new RuntimeException('Not the approved disposable FT database');
}

$mode = $argv[1] ?? '';
$cache = Cache::store('database');
$result = null;

switch ($mode) {
    case 'schema':
        $result = [
            'server' => DB::selectOne('SELECT VERSION() AS version, @@session.time_zone AS timezone, @@default_storage_engine AS engine'),
            'tables' => DB::select("SELECT TABLE_NAME AS name, ENGINE AS engine FROM information_schema.TABLES WHERE TABLE_SCHEMA=DATABASE() ORDER BY TABLE_NAME"),
            'columns' => DB::select("SELECT TABLE_NAME AS name, COLUMN_NAME AS col, COLUMN_TYPE AS type, IS_NULLABLE AS nullable, COLLATION_NAME AS collation, EXTRA AS extra FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() ORDER BY TABLE_NAME, ORDINAL_POSITION"),
            'indexes' => DB::select("SELECT TABLE_NAME AS name, INDEX_NAME AS idx, NON_UNIQUE AS non_unique, SEQ_IN_INDEX AS seq, COLUMN_NAME AS col FROM information_schema.STATISTICS WHERE TABLE_SCHEMA=DATABASE() ORDER BY TABLE_NAME, INDEX_NAME, SEQ_IN_INDEX"),
        ];
        break;
    case 'put':
        $cache->put('ft-persistence', 'fixture', 600);
        $result = true;
        break;
    case 'get':
        $result = $cache->get('ft-persistence');
        break;
    case 'dispatch':
        Queue::connection('database')->push(new FoundationSmokeJob('ft-success'));
        Queue::connection('database')->push(new FoundationSmokeJob('ft-recovered', true));
        $result = true;
        break;
    case 'status':
        $failed = DB::table('failed_jobs')->get(['uuid', 'exception']);
        $result = [
            'success' => $cache->get('ft-success'),
            'recovered' => $cache->get('ft-recovered'),
            'scheduled' => $cache->get('ft-scheduled'),
            'queued' => DB::table('jobs')->count(),
            'failed' => $failed->map(fn ($job) => [
                'uuid' => $job->uuid,
                'intentional' => str_contains($job->exception, 'FT intentional failure'),
            ])->all(),
        ];
        break;
    case 'authorize-recovery':
        $cache->put('ft-recovery-authorized', true, 300);
        $result = true;
        break;
    case 'cleanup':
        foreach (['ft-persistence', 'ft-success', 'ft-recovered', 'ft-scheduled', 'ft-recovery-authorized'] as $key) {
            $cache->forget($key);
        }
        $result = true;
        break;
    default:
        throw new RuntimeException('Unknown FT probe');
}

echo json_encode($result, JSON_THROW_ON_ERROR), PHP_EOL;
