//go:build !table

// Package stock keeps how many units there are of each product.
package stock

type line struct {
	sku   string
	units int
}

// Stock is what there is. Its zero value is empty.
type Stock struct{ lines []line }

// Receive adds units of a product.
func (s *Stock) Receive(sku string, n int) {
	for i := range s.lines {
		if s.lines[i].sku == sku {
			s.lines[i].units += n
			return
		}
	}
	s.lines = append(s.lines, line{sku, n})
}

// Of is how many units there are of a product.
func (s *Stock) Of(sku string) int {
	for _, l := range s.lines {
		if l.sku == sku {
			return l.units
		}
	}
	return 0
}
