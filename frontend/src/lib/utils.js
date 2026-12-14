import { clsx } from 'clsx'
import { twMerge } from 'tailwind-merge'

// Une clases de Tailwind sin duplicar utilidades en conflicto.
export function cn(...inputs) {
  return twMerge(clsx(inputs))
}
