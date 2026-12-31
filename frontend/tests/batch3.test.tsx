import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import { Modal } from '../src/components/ui/Modal';

describe('Batch 3 UI Components', () => {
  it('renders Modal when open is true', () => {
    render(
      <Modal open={true} title="Confirm Delete" onClose={() => {}}>
        <p>Are you sure?</p>
      </Modal>
    );
    expect(screen.getByRole('dialog')).toBeInTheDocument();
    expect(screen.getByText('Confirm Delete')).toBeInTheDocument();
  });
});
