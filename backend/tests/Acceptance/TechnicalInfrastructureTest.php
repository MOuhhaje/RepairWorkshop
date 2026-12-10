<?php

namespace Tests\Acceptance;

use Illuminate\Session\DatabaseSessionHandler;
use Illuminate\Support\Facades\Cache;
use Illuminate\Support\Facades\DB;
use Tests\TestCase;

class TechnicalInfrastructureTest extends TestCase
{
    protected function setUp(): void
    {
        parent::setUp();
        $this->assertSame('1', getenv('REPAIRFLOW_FT_DDL'));
        $this->assertSame('db', config('database.connections.mysql.host'));
        $this->assertSame('repairflow_test', DB::connection()->getDatabaseName());
        $this->assertSame('repairflow_test', DB::selectOne('SELECT DATABASE() AS db')->db);
    }

    public function test_database_session_handler_round_trip(): void
    {
        $handler = new DatabaseSessionHandler(DB::connection(), 'sessions', 30);
        $id = 'ft-session-'.bin2hex(random_bytes(12));
        try {
            $this->assertTrue($handler->write($id, '{"fixture":"technical"}'));
            $this->assertSame('{"fixture":"technical"}', $handler->read($id));
            $this->assertSame(1, DB::table('sessions')->where('id', $id)->count());
            $this->assertTrue($handler->destroy($id));
            $this->assertSame('', $handler->read($id));
        } finally {
            DB::table('sessions')->where('id', $id)->delete();
        }
    }

    public function test_database_cache_expiration_and_mutex(): void
    {
        $cache = Cache::store('database');
        $key = 'ft-cache-'.bin2hex(random_bytes(12));
        $lock = $cache->lock($key, 30);
        $other = $cache->lock($key, 30);
        try {
            $cache->put($key, 'fixture', 60);
            $this->assertSame('fixture', $cache->get($key));
            $this->assertTrue($lock->get());
            $this->assertFalse($other->get());
            $this->assertTrue($lock->release());
            $this->assertTrue($other->get());
            $this->travel(61)->seconds();
            $this->assertNull($cache->get($key));
        } finally {
            $this->travelBack();
            $lock->release();
            $other->release();
            $cache->forget($key);
        }
    }

    public function test_mysql_transaction_rolls_back_technical_fixture(): void
    {
        $key = 'ft-transaction-'.bin2hex(random_bytes(12));
        DB::beginTransaction();
        try {
            DB::table('cache')->insert(['key' => $key, 'value' => 'fixture', 'expiration' => time() + 60]);
            $this->assertSame(1, DB::table('cache')->where('key', $key)->count());
        } finally {
            DB::rollBack();
        }
        $this->assertSame(0, DB::table('cache')->where('key', $key)->count());
    }

    public function test_database_queue_and_failed_job_schema(): void
    {
        $this->assertSame(0, DB::table('jobs')->count());
        $this->assertSame(0, DB::table('failed_jobs')->count());
        $this->assertSame(5, DB::table('migrations')->count());
    }
}
