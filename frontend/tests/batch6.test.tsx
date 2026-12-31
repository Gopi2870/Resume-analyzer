import { render, screen, fireEvent } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import { Tabs } from '../src/components/ui/Tabs';
import { ProgressBar } from '../src/components/ui/ProgressBar';

describe('Batch 6 UI Components', () => {
  it('switches Tabs on click', () => {
    render(
      <Tabs
        items={[
          { id: 'a', label: 'Tab A', content: <p>Content A</p> },
          { id: 'b', label: 'Tab B', content: <p>Content B</p> },
        ]}
      />
    );
    expect(screen.getByText('Content A')).toBeInTheDocument();
    fireEvent.click(screen.getByText('Tab B'));
    expect(screen.getByText('Content B')).toBeInTheDocument();
  });

  it('renders ProgressBar', () => {
    render(<ProgressBar value={75} label="Completion" />);
    expect(screen.getByText('75%')).toBeInTheDocument();
  });
});
