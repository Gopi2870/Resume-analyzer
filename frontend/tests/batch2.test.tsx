import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import { ScoreGauge } from '../src/components/ui/ScoreGauge';
import { SkillBarChart } from '../src/components/ui/SkillBarChart';

describe('Batch 2 UI Components', () => {
  it('renders ScoreGauge with percentage', () => {
    render(<ScoreGauge score={84.5} label="ATS Compatibility" />);
    expect(screen.getByText('84.5%')).toBeInTheDocument();
    expect(screen.getByText('ATS Compatibility')).toBeInTheDocument();
  });

  it('renders SkillBarChart items', () => {
    render(<SkillBarChart items={[{ name: 'Python', value: 90 }]} />);
    expect(screen.getByText('Python')).toBeInTheDocument();
    expect(screen.getByText('90%')).toBeInTheDocument();
  });
});
