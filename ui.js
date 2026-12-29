const field = id => document.getElementById(id)
const mm = id => field(id).valueAsNumber
const format = (n, places = 2) => n.toLocaleString('en-US', { maximumFractionDigits: places })
function show(id, label, hint = '') {
  const target = field(id)
  target.replaceChildren()
  if (hint) {
    const strong = document.createElement('strong')
    strong.textContent = label
    target.append(strong, document.createTextNode(hint))
  } else target.textContent = label
}
function readPrint() {
  const reading = printCheck(mm('wide'), mm('high'))
  if (!reading) {
    show('printer', field('wide').value || field('high').value
      ? 'Enter both sides in millimetres, from 10 to 50 mm.'
      : 'Enter both measurements to check the scale.')
    return
  }
  const messages = {
    near: 'Both sides are within 0.25 mm of the target. Check the 100 mm line too.',
    scaled: 'Check paper size, disable Fit and reprint at 100%. Measure again before cutting.',
    uneven: 'The axes differ by more than 0.25 mm. Measure again. One scale setting cannot correct uneven distortion.'
  }
  show('printer', format(100 * reading.x, 2) + '% wide · ' + format(100 * reading.y, 2) + '% high', messages[reading.state])
}
function readSize() {
  const result = detailWidth(mm('before'), mm('piece'), mm('after'))
  if (!result) {
    show('scale','Use 1–5,000 mm for board edges and at least 0.01 mm for the detail. It must fit the old edge.')
    return
  }
  const width = result.width < 0.01 ? 'Under 0.01' : format(result.width)
  show('scale', width + ' mm wide', format(mm('piece'), 4) + ' × ' + format(mm('after'), 4) + ' ÷ ' + format(mm('before'), 4) + ' mm. Compare with the test widths on paper.')
}
for (const name of ['wide', 'high']) field(name).addEventListener('input', readPrint)
for (const name of ['piece', 'before', 'after']) field(name).addEventListener('input', readSize)
for (const [id,value] of [['try', '24'], ['clear', '']]) {
  field(id).addEventListener('click', () => {
    field('wide').value = field('high').value = value
    readPrint()
  })
}
field('reset').addEventListener('click', () => {
  for (const id of ['piece', 'before', 'after']) field(id).value = field(id).defaultValue
  readSize()
})
readPrint()
readSize()
