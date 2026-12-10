import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { resolve } from 'node:path';

const directory = new URL('../../docs/04-architecture/api-design/', import.meta.url);
export const historical = readFileSync(new URL('openapi.yaml', directory), 'utf8');
export const current = readFileSync(new URL('openapi-v0.19.1.yaml', directory), 'utf8');

export function assertApprovedDelta(oldContract, newContract) {
  const bytes = Buffer.from(oldContract, 'utf8');
  const blob = createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex');
  if (blob !== '17ba1eb617aba9080efb09f57c8425500500360f') {
    throw new Error('Historical v0.19 changed');
  }
  const oldName = 'PieceLimitée';
  if (oldContract.split(oldName).length !== 3 ||
      oldContract.split("  version: '0.19'\n").length !== 2) {
    throw new Error('Unexpected historical contract structure');
  }
  const approved = oldContract
    .replace("  version: '0.19'\n", "  version: '0.19.1'\n")
    .replaceAll(oldName, 'PieceLimitee');
  if (approved !== newContract) {
    throw new Error('Contract drift outside QA-C01');
  }
}

if (process.argv[1] && fileURLToPath(import.meta.url) === resolve(process.argv[1])) {
  assertApprovedDelta(historical, current);
  console.log('QA-C01: exact approved delta; historical v0.19 intact');
}
