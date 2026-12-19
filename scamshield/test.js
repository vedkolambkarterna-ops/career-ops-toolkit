const assert = require('node:assert/strict')
const html = require('node:fs').readFileSync(__dirname + '/index.html','utf8')
const source = html.split('<script>')[1].split('</script>')[0]
const elements = {}
function make(){
  return {children:[], append(...items){this.children.push(...items)},replaceChildren(){this.children=[]},focus(){}}
}
const document = { getElementById(id){return elements[id] ||= make()},createElement:make,querySelectorAll(){return []} }
require('node:vm').runInNewContext(source,{document})
const examples = Array.from(html.matchAll(/data-demo="([^"]+)"/g),m=>m[1])
assert.equal(examples.length,3)
for(const [input,n] of [[examples[0],1],[examples[1],2],[examples[2],0],['send your password',1],['buy gift cards',1],['Install AnyDesk',1],['send\nyour OTP',1],['<img src=x>',0],['   ',0]]){
  elements.msg.value=input
  elements.msg.oninput()
  assert.equal(elements.items.children.length,0)
  elements.review.onclick()
  assert.equal(elements.items.children.length,n,input)
}
elements.clear.onclick()
assert.equal(elements.msg.value,'')
console.log('9 message cases and reset passed')
