import { formatCurrency, formatPercent, formatDate } from '@/lib/utils'

describe('Utility Functions', () => {
  describe('formatCurrency', () => {
    it('formats positive numbers correctly', () => {
      expect(formatCurrency(1000)).toBe('$1,000.00')
      expect(formatCurrency(1000000)).toBe('$1,000,000.00')
    })

    it('formats negative numbers correctly', () => {
      expect(formatCurrency(-500)).toBe('-$500.00')
    })

    it('formats decimals correctly', () => {
      expect(formatCurrency(123.45)).toBe('$123.45')
    })
  })

  describe('formatPercent', () => {
    it('formats percentages correctly', () => {
      expect(formatPercent(0.1234)).toBe('12.34%')
      expect(formatPercent(0.5)).toBe('50.00%')
      expect(formatPercent(1)).toBe('100.00%')
    })

    it('formats negative percentages correctly', () => {
      expect(formatPercent(-0.05)).toBe('-5.00%')
    })
  })

  describe('formatDate', () => {
    it('formats Date objects correctly', () => {
      const date = new Date('2024-01-15')
      const formatted = formatDate(date)
      expect(formatted).toContain('Jan')
      expect(formatted).toContain('15')
      expect(formatted).toContain('2024')
    })

    it('formats date strings correctly', () => {
      const formatted = formatDate('2024-06-20')
      expect(formatted).toContain('Jun')
      expect(formatted).toContain('20')
      expect(formatted).toContain('2024')
    })
  })
})
