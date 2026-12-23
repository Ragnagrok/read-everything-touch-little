//go:build table

// Package stock keeps how many units there are of each product.
package stock

// Stock is what there is. Its zero value is empty.
type Stock struct{ units map[string]int }

// Receive adds units of a product.
func (s *Stock) Receive(sku string, n int) {
	if s.units == nil {
		s.units = map[string]int{}
	}
	s.units[sku] += n
}

// Of is how many units there are of a product.
func (s *Stock) Of(sku string) int { return s.units[sku] }
