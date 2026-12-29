// All dimensions are millimetres. Do not round intermediate values.
function printCheck(width, height) {
  // The tolerance applies independently to both dimensions of a 25 mm square.
  if (![width, height].every(n => Number.isFinite(n) && n >= 10 && n <= 50)) return null
  const x = width / 25
  const y = height / 25
  const close = Math.max(Math.abs(width - 25), Math.abs(height - 25)) <= 0.25
  const uneven = Math.abs(width - height) > 0.25
  return { x, y, state: uneven ? 'uneven' : close ? 'near' : 'scaled' }
}

function detailWidth(longSide, detail, target) {
  if (![longSide, detail, target].every(n => Number.isFinite(n) && n > 0)) return null
  if (detail > longSide || longSide > 5000 || target > 5000 || longSide < 1 || target < 1 || detail < 0.01) return null
  return { factor: target / longSide, width: detail * target / longSide }
}

if (typeof module !== 'undefined') module.exports = { printCheck, detailWidth }
