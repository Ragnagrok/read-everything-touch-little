class Stock {
  #units;
  constructor() {
    this.#units = new Map();
  }
  receive(sku, n) {
    if (n <= 0) throw new Error("not above zero");
    this.#units.set(sku, this.of(sku) + n);
  }
  of(sku) {
    return this.#units.get(sku) ?? 0;
  }
}

const stock = new Stock();
stock.receive("PEN", 3);
stock.#units.set("PEN", -5);
console.log(stock.of("PEN"));
