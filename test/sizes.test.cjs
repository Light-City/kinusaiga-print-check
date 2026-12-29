const test = require('node:test')
const assert = require('node:assert/strict')
const { printCheck, detailWidth } = require('../check.js')

test('100%, uniform shrink, distortion and 1% boundary', () => {
  assert.deepEqual(printCheck(25,25), { x:1, y:1, state:'near' })
  assert.deepEqual(printCheck(24,24), { x:.96, y:.96, state:'scaled' })
  assert.equal(printCheck(25.25,25.25).state, 'near')
  assert.equal(printCheck(24.74,24.74).state, 'scaled')
  assert.equal(printCheck(24,25).state, 'uneven')
  assert.equal(printCheck(25.2,24.8).state, 'uneven')
})
test('scales the printed feature with the long side only', () => {
  assert.equal(detailWidth(180,4.6875,320).width.toFixed(1),'8.3')
  assert.equal(detailWidth(180,4.7,320).width.toFixed(1),'8.4')
  assert.equal(detailWidth(100,5,50).width,2.5)
  assert.equal(detailWidth(180,10,180).width,10)
  assert.equal(detailWidth(25.4,3.175,50.8).width,6.35)
})
test('reject empty, invalid and implausible inputs', () => {
  for (const n of [NaN,Infinity,0,-2,5001,'25',undefined]) {
    assert.equal(printCheck(n,25),null)
    assert.equal(detailWidth(180,n,320),null)
    assert.equal(detailWidth(n,5,180),null)
    assert.equal(detailWidth(180,5,n),null)
  }
  assert.equal(detailWidth(10,12,70),null)
  assert.equal(detailWidth(0.9,0.1,100),null)
  assert.equal(printCheck(1,1),null)
})
