import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import { Button } from '../src/components/ui/Button';
import { Badge } from '../src/components/ui/Badge';
import { Card, CardContent, CardHeader } from '../src/components/ui/Card';

describe('UI Primitives', () => {
  it('renders Button with text', () => {
    render(<Button variant="primary">Upload Resume</Button>);
    expect(screen.getByRole('button', { name: /Upload Resume/i })).toBeInTheDocument();
  });

  it('renders Badge and Card', () => {
    render(
      <Card>
        <CardHeader>Analysis</CardHeader>
        <CardContent>
          <Badge variant="success">ATS Ready</Badge>
        </CardContent>
      </Card>
    );
    expect(screen.getByText('Analysis')).toBeInTheDocument();
    expect(screen.getByText('ATS Ready')).toBeInTheDocument();
  });
});
