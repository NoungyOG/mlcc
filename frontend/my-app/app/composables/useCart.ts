export type CartItem = {
  id: string | number
  title: string
  price: number
  duration?: number
  tag?: string
  image?: string
  qty: number
}

const LS_KEY = 'lernc_cart_v1'

export const useCart = () => {
  const items = useState<CartItem[]>('cart_items', () => [])

  // โหลดจาก localStorage
  const hydrate = () => {
    if (process.server) return
    try {
      const raw = localStorage.getItem(LS_KEY)
      if (raw) items.value = JSON.parse(raw)
    } catch (e) {
      items.value = []
    }
  }

  // เซฟลง localStorage
  const persist = () => {
    if (process.server) return
    localStorage.setItem(LS_KEY, JSON.stringify(items.value))
  }

  // เพิ่มสินค้า
  const add = (item: Omit<CartItem, 'qty'>, qty = 1) => {
    const found = items.value.find((x) => x.id === item.id)
    if (found) found.qty += qty
    else items.value.unshift({ ...item, qty })
    persist()
  }

  const inc = (id: CartItem['id']) => {
    const it = items.value.find((x) => x.id === id)
    if (!it) return
    it.qty++
    persist()
  }

  const dec = (id: CartItem['id']) => {
    const it = items.value.find((x) => x.id === id)
    if (!it) return
    if (it.qty > 1) it.qty--
    persist()
  }

  const remove = (id: CartItem['id']) => {
    items.value = items.value.filter((x) => x.id !== id)
    persist()
  }

  const clear = () => {
    items.value = []
    persist()
  }

  const count = computed(() => items.value.reduce((sum, it) => sum + it.qty, 0))
  const subtotal = computed(() => items.value.reduce((sum, it) => sum + it.price * it.qty, 0))

  return { items, hydrate, add, inc, dec, remove, clear, count, subtotal }
}
