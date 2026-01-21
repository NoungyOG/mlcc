export default defineNuxtPlugin(() => {
  const cart = useCart()
  cart.hydrate()
})
