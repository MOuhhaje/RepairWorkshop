<?php

namespace Tests\Feature;

use Tests\TestCase;

class FoundationTest extends TestCase
{
    public function test_framework_health_endpoint_is_reachable(): void
    {
        $this->get('/up')->assertOk();
    }

    public function test_unknown_api_path_is_not_a_successful_spa_response(): void
    {
        $this->get('/api/v1/__foundation_missing__')
            ->assertNotFound()
            ->assertJsonStructure(['message']);
    }

    public function test_no_login_command_is_exposed_yet(): void
    {
        $this->postJson('/login', [])->assertNotFound();
    }
}
