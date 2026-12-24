const assert=require("node:assert/strict");
const {deflateSync}=require("node:zlib");
function crc32(data){
 let crc=0xffffffff;
 for(const byte of data){
  crc^=byte;
  for(let bit=0;bit<8;bit++)crc=(crc>>>1)^((crc&1)?0xedb88320:0);
 }
 return (crc^0xffffffff)>>>0;
}
const {submitPublication}=require("./publication145.cjs");

function png(width,height){
 const header=Buffer.alloc(13);
 header.writeUInt32BE(width,0);header.writeUInt32BE(height,4);header[8]=8;header[9]=2;
 function chunk(name,data){
  const kind=Buffer.from(name), size=Buffer.alloc(4), crc=Buffer.alloc(4);
  size.writeUInt32BE(data.length);crc.writeUInt32BE(crc32(Buffer.concat([kind,data])));
  return Buffer.concat([size,kind,data,crc]);
 }
 return Buffer.concat([Buffer.from("89504e470d0a1a0a","hex"),
  chunk("IHDR",header),chunk("IDAT",deflateSync(Buffer.alloc((1+width*3)*height))),chunk("IEND",Buffer.alloc(0))]);
}
module.exports=async function coverInput(page,name,getState){
 assert.equal(new URL(page.url()).hostname,"127.0.0.1");
 const files=page.locator("#files"),cover=page.locator("#cover-attachment"),title=page.locator("#title"),body=page.locator("#body");
 const state=await getState(), titleValue=await title.inputValue(), text=await body.inputValue();
 assert.ok(state&&titleValue&&text);
 const attempted=[];
 for(const [label,buffer] of [["malformed",Buffer.from("not a PNG")],["dimension",png(2049,1)]]){
  assert.ok(buffer.length<250000);
  await files.setInputFiles({name,mimeType:"image/png",buffer});
  await cover.selectOption(name);
  const reply=page.waitForResponse(r=>r.request().method()==="POST"&&r.url().endsWith("/revisions"));
  await submitPublication(page);
  const response=await reply;
  assert.equal(response.status(),422,"[cover-server-"+label+"-rejected]");
  const sent=response.request().postDataJSON();
  assert.equal(sent.cover_attachment,name);
  assert.equal(sent.attachments.find(item=>item.name===name).data,buffer.toString("base64"));
  attempted.push(label);
  await page.locator("#operation-status").filter({hasText:"静止PNG（最大2048ピクセル"}).waitFor();
  assert.equal(await title.inputValue(),titleValue);
  assert.equal(await body.inputValue(),text);
  assert.equal(await cover.inputValue(),name);
  assert.deepEqual(await files.evaluate(node=>Array.from(node.files,file=>file.name)),[name]);
  assert.deepEqual(await getState(),state,"[cover-server-rejected-no-change]");
 }
 assert.deepEqual(attempted,["malformed","dimension"]);
};
module.exports.png=png;
