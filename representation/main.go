// The one who uses the stock. It is the same file for the two ways to keep it.
package main

import (
	"fmt"
	"os"
	"time"

	"representation/stock"
)

func main() {
	const products, rounds = 5000, 20
	var s stock.Stock
	start := time.Now()
	for r := range rounds {
		for p := range products {
			s.Receive(fmt.Sprintf("SKU-%d", p), r)
		}
	}
	total := 0
	for p := range products {
		total += s.Of(fmt.Sprintf("SKU-%d", p))
	}
	fmt.Println(total)
	fmt.Fprintf(os.Stderr, "%.3f s\n", time.Since(start).Seconds())
}
