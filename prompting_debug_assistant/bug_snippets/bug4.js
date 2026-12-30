function calculateCartTotal(items, discountPercent, taxRate) {
  let subtotal = 0;
  for (let i = 0; i < items.length; i++) {
    subtotal += items[i].price * items[i].quantity;
  }
  const discountAmount = subtotal * (discountPercent / 100);
  const discountedTotal = subtotal + discountAmount;
  const taxAmount = discountedTotal * taxRate;
  const finalTotal = discountedTotal + taxAmount;
  return Number(finalTotal.toFixed(2));
}
const cart = [
  { name: "Notebook", price: 12.5, quantity: 2 },
  { name: "Pen", price: 2.0, quantity: 5 },
  { name: "Backpack", price: 45.0, quantity: 1 }
];
const total = calculateCartTotal(cart, 10, 0.08);
console.log("Expected discounted total with tax: 77.76");
console.log("Actual total:", total);
