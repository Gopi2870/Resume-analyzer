import { test, expect } from '@playwright/test';

test.describe('AI Resume Analyzer E2E', () => {
  test('landing page loads and navigates to login', async ({ page }) => {
    await page.goto('http://localhost:5173/');
    await expect(page.getByText('ResumeAI')).toBeVisible();
    await page.getByRole('link', { name: 'Sign In' }).click();
    await expect(page).toHaveURL(/\/login/);
  });
});
