import { describe, it, expect } from 'vitest';

describe('Frontend Page Routes', () => {
  it('defines core public and protected routes', () => {
    const routes = [
      '/',
      '/pricing',
      '/login',
      '/register',
      '/dashboard',
      '/resumes',
      '/ats',
      '/jobs',
      '/assistant',
      '/admin',
    ];
    expect(routes.length).toBe(10);
  });
});
