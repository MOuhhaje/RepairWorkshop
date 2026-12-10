import { test } from 'node:test';
import assert from 'node:assert/strict';
import { assertApprovedDelta, historical, current } from './contract-guard.mjs';

test('exact approved revision passes', () => {
  assert.doesNotThrow(() => assertApprovedDelta(historical, current));
});
test('historical modification is rejected', () => {
  assert.throws(() => assertApprovedDelta(historical + '\n', current), /Historical/);
});
test('route change is rejected', () => {
  assert.throws(() => assertApprovedDelta(historical, current.replace('  /login:', '  /signin:')), /drift/);
});
test('schema change is rejected', () => {
  assert.throws(() => assertApprovedDelta(historical, current.replace('additionalProperties: false', 'additionalProperties: true')), /drift/);
});
test('incorrect reference is rejected', () => {
  assert.throws(() => assertApprovedDelta(historical, current.replace('#/components/schemas/PieceLimitee', '#/components/schemas/PieceLimitée')), /drift/);
});
test('unapproved version change is rejected', () => {
  assert.throws(() => assertApprovedDelta(historical, current.replace("version: '0.19.1'", "version: '0.20'")), /drift/);
});
