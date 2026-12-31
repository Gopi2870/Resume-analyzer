import { describe, it, expect } from 'vitest';
import { RESUME_TEMPLATES } from '../src/features/builder/templates';

describe('Resume Builder Templates', () => {
  it('provides modern, classic, and minimalist templates', () => {
    expect(RESUME_TEMPLATES.map((t) => t.id)).toEqual(['modern', 'classic', 'minimalist']);
  });
});
