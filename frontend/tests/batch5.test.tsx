import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import { DataTable } from '../src/components/ui/DataTable';
import { EmptyState } from '../src/components/ui/EmptyState';

describe('Batch 5 UI Components', () => {
  it('renders DataTable rows', () => {
    render(
      <DataTable
        columns={[{ key: 'name', header: 'Name' }]}
        rows={[{ name: 'Alice' }]}
      />
    );
    expect(screen.getByText('Alice')).toBeInTheDocument();
  });

  it('renders EmptyState', () => {
    render(<EmptyState title="No Data" description="Upload a resume to begin." />);
    expect(screen.getByText('No Data')).toBeInTheDocument();
  });
});
